#!/usr/bin/env node
import 'dotenv/config';
import { program } from 'commander';
import chalk from 'chalk';
import ora from 'ora';
import { streamText } from 'ai';

import { printHeader, printError, streamWithSpinner } from './ui.js';
import { providerLabel, resolveModel } from './providers.js';
import { runWizard } from './menu.js';
import { loadSkillPrompt, loadAkitaPrompt, loadCodeContext } from './context.js';
import { runAkitaReview } from './reviewer.js';

// ─── Types ────────────────────────────────────────────────────────────────────

type CommandMode = 'chat' | 'review' | 'qa' | 'red-team' | 'blue-team' | 'hacker' | 'fix';

// ─── Constants ────────────────────────────────────────────────────────────────

const SPINNER_OPTS = {
    text: chalk.hex('#e94560').bold('Gerando com IA...'),
    spinner: 'dots',
    color: 'red',
} as const;

/**
 * Mode-specific system prompt suffixes injected after the base SKILL.md.
 * Each suffix activates a different operational persona for the AI.
 * 'fix' mode uses FIXMODE.md loaded separately (see buildSystem).
 * [BR-08] → [TECH-10]: Mode suffix is appended at runtime, not hardcoded.
 */
const MODE_SUFFIXES: Omit<Record<CommandMode, string>, 'fix'> & { fix?: string } = {
    chat: '',
    review: `
---
## MODO ATIVO: Code Analyst / Reviewer
Execute o checklist completo: 🔴 Bloqueadores → 🟡 Sugestões → 🟢 Cosméticos.
Detecte Code Smells e verifique OWASP Top 10.
Rastreie [BR-XX] e gere: CodeReview.md + RefactorPlan.md + SecurityAudit.md.`,
    qa: `
---
## MODO ATIVO: QA Engineer
Mapeie todas as regras [BR-XX] encontradas, verifique cobertura de testes (✅/⚠️/❌).
Detecte anti-padrões de teste. Gere: QAReport.md + TestPlan.md.`,
    'red-team': `
---
## MODO ATIVO: Red Team
Pense como atacante externo. Use OWASP + MITRE ATT&CK.
Classifique por CVSS 3.1. Cada achado deve ter mitigação técnica.
Gere: RedTeamReport.md + AttackSurface.md.`,
    'blue-team': `
---
## MODO ATIVO: Blue Team
Audie controles defensivos usando CIS Controls v8 + NIST CSF 2.0.
Gere: BlueTeamReport.md + SecurityHardening.md + IncidentResponsePlaybook.md.`,
    hacker: `
---
## MODO ATIVO: Hacker (Ethical)
Pense como criminoso motivado (Recon → Escalada → Exfiltração → Invisibilidade).
Output é RELATÓRIO DE PROTEÇÃO: Seção 1 mindset atacante, Seção 2 como se proteger.
Gere: HackerReport.md.`,
};

// ─── Core helpers ─────────────────────────────────────────────────────────────

/**
 * Builds the full system prompt for a given mode.
 * Fix mode loads FIXMODE.md via loadAkitaPrompt-style loader in context.ts.
 */
async function buildSystem(mode: CommandMode): Promise<string> {
    if (mode === 'fix') {
        // Fix mode: load base skill + FIXMODE protocol (already in FIXMODE.md resource)
        const skill = await loadSkillPrompt();
        const fixmode = await loadAkitaPrompt('STAFF_FIXMODE_PATH', '../resources/FIXMODE.md');
        return `${skill}\n\n---\n\n${fixmode}`;
    }
    const skill = await loadSkillPrompt();
    return skill + (MODE_SUFFIXES[mode] ?? '');
}

/** Creates a branded spinner and starts it. */
function startSpinner(): ReturnType<typeof ora> {
    return ora(SPINNER_OPTS).start();
}

/**
 * Two-pass AI pipeline:
 *   1. Streams the first AI pass (generation) to the terminal.
 *   2. Automatically pipes the full output to the Método Akita reviewer.
 *
 * [BR-10] → [TECH-14]: All generation modes are reviewed by the Akita pipeline.
 */
async function runStream(
    system: string,
    userMessage: string,
    spinner: ReturnType<typeof ora>
): Promise<void> {
    // ── Pass 1: Generate ────────────────────────────────────────────────────────
    const { textStream } = streamText({
        model: resolveModel(),
        system,
        messages: [{ role: 'user', content: userMessage }],
        maxTokens: 16_384,
    });

    const generatedOutput = await streamWithSpinner(textStream, spinner);

    // ── Pass 2: Método Akita Review ─────────────────────────────────────────────
    await runAkitaReview(generatedOutput);
}

// ─── Interactive wizard entry-point (no CLI args) ─────────────────────────────

if (process.argv.length <= 2) {
    const { command, contextPath, testsPath, userPrompt, spinner } = await runWizard();
    const mode = command as CommandMode;
    const system = await buildSystem(mode);

    let userMessage = userPrompt;

    // Modes with code context injection
    if (mode !== 'chat' && mode !== 'fix') {
        const src = await loadCodeContext(contextPath);

        if (mode === 'qa') {
            const tests = await loadCodeContext(testsPath, 20);
            userMessage = `Execute o modo ${mode} na seguinte base de código:\n\n## CÓDIGO\n${src}\n\n## TESTES\n${tests}`;
        } else {
            userMessage = `Execute o modo ${mode} na seguinte base de código:\n\n${src}`;
        }
    }

    await runStream(system, userMessage, spinner).catch(err => {
        spinner.fail(chalk.red('Erro ao gerar resposta'));
        printError(String(err));
    });

    process.exit(0);
}

// ─── Commander — direct subcommand invocation ────────────────────────────────

program
    .name('staff-ai')
    .description('Staff Engineer AI Brain — CLI powered by Vercel AI SDK')
    .version('1.0.0');

// [0] Chat — executes exactly what was asked; auto-detects FIXMODE keyword
program
    .command('chat [prompt...]', { isDefault: true })
    .description('Staff Engineer Brain — executa exatamente o que foi pedido (FIXMODE ativado por palavra-chave)')
    .action(async (parts: string[]) => {
        const userMessage = parts.join(' ').trim();
        if (!userMessage) printError('Forneça um prompt. Ex: staff-ai "Crie um endpoint REST"');

        // Auto-detect FIXMODE keyword prefix in direct invocation
        const isFixMode = userMessage.toUpperCase().startsWith('FIXMODE');
        const mode: CommandMode = isFixMode ? 'fix' : 'chat';

        printHeader(providerLabel(), isFixMode ? '🔧 Fix Mode (FIXMODE)' : undefined);
        const spinner = startSpinner();
        const system = await buildSystem(mode);

        await runStream(system, userMessage, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

// [1] Code Analyst / Reviewer
program
    .command('review')
    .description('Code Analyst / Reviewer mode → Método Akita review automático')
    .option('-c, --context <path>', 'Caminho do código', './src')
    .action(async (opts: { context: string }) => {
        printHeader(providerLabel(), '🔍 Code Analyst');
        const spinner = startSpinner();
        const [system, src] = await Promise.all([buildSystem('review'), loadCodeContext(opts.context)]);

        await runStream(system, src, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

// [2] QA Engineer
program
    .command('qa')
    .description('QA Engineer mode → Método Akita review automático')
    .option('-c, --context <path>', 'Caminho do código', './src')
    .option('-t, --tests <path>', 'Caminho dos testes', './tests')
    .action(async (opts: { context: string; tests: string }) => {
        printHeader(providerLabel(), '🧪 QA Engineer');
        const spinner = startSpinner();
        const [system, src, tests] = await Promise.all([
            buildSystem('qa'),
            loadCodeContext(opts.context),
            loadCodeContext(opts.tests, 20),
        ]);
        const userMessage = `## CÓDIGO\n${src}\n\n## TESTES\n${tests}`;

        await runStream(system, userMessage, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

// [3] Red Team
program
    .command('red-team')
    .description('Red Team — segurança ofensiva (OWASP + MITRE ATT&CK) → Akita review')
    .option('-c, --context <path>', 'Caminho do projeto', './src')
    .action(async (opts: { context: string }) => {
        printHeader(providerLabel(), '🔴 Red Team');
        const spinner = startSpinner();
        const [system, src] = await Promise.all([buildSystem('red-team'), loadCodeContext(opts.context)]);

        await runStream(system, src, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

// [4] Blue Team
program
    .command('blue-team')
    .description('Blue Team — hardening defensivo (CIS + NIST CSF) → Akita review')
    .option('-c, --context <path>', 'Caminho do projeto', './src')
    .action(async (opts: { context: string }) => {
        printHeader(providerLabel(), '🔵 Blue Team');
        const spinner = startSpinner();
        const [system, src] = await Promise.all([buildSystem('blue-team'), loadCodeContext(opts.context)]);

        await runStream(system, src, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

// [5] Hacker (Ethical)
program
    .command('hacker')
    .description('Hacker mode — mindset criminoso → relatório de proteção → Akita review')
    .option('-c, --context <path>', 'Caminho do projeto', './src')
    .action(async (opts: { context: string }) => {
        printHeader(providerLabel(), '💀 Hacker Mode (Ethical)');
        const spinner = startSpinner();
        const [system, src] = await Promise.all([buildSystem('hacker'), loadCodeContext(opts.context)]);

        await runStream(system, src, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

// [6] Fix Mode — FIXMODE protocol
program
    .command('fix [description...]')
    .description('Fix Mode — corrige bugs com Triage→RCA→Patch mínimo→Testes→Rollback. Aceita texto, print e áudio transcrito.')
    .action(async (parts: string[]) => {
        const raw = parts.join(' ').trim();
        const userMessage = raw.toUpperCase().startsWith('FIXMODE') ? raw : `FIXMODE ${raw}`;

        printHeader(providerLabel(), '🔧 Fix Mode (FIXMODE)');
        const spinner = startSpinner();
        const system = await buildSystem('fix');

        await runStream(system, userMessage, spinner)
            .catch(err => { spinner.fail(); printError(String(err)); });
    });

program.parse(process.argv);
