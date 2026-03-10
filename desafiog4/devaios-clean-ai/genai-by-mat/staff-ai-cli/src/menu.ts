import * as rl from 'node:readline/promises';
import { stdin as input, stdout as output } from 'node:process';
import chalk from 'chalk';
import ora, { type Ora } from 'ora';

// ─── Types ────────────────────────────────────────────────────────────────────

export interface WizardResult {
    command: string;
    contextPath: string;
    testsPath: string;
    userPrompt: string;
    spinner: Ora;
}

interface Service {
    key: string;
    label: string;
    icon: string;
    command: string;
    needsContext: boolean;
    description: string;
}

// ─── Constants ────────────────────────────────────────────────────────────────

const ACCENT = '#e94560';
const HIGHLIGHT = '#f5a623';
const DIM_LINE = '  ──────────────────────────────────────────────────────────────';

const SERVICES: Service[] = [
    { key: '0', icon: '💬', label: 'Chat / Staff Engineer Brain', command: 'chat', needsContext: false, description: 'Responde exatamente o que foi pedido (regras, arquitetura, código)' },
    { key: '1', icon: '🔍', label: 'Code Analyst / Reviewer', command: 'review', needsContext: true, description: 'Analisa código como Staff Engineer — bloqueadores, sugestões, OWASP' },
    { key: '2', icon: '🧪', label: 'QA Engineer', command: 'qa', needsContext: true, description: 'Mapeia cobertura de testes, detecta anti-padrões e gera TestPlan.md' },
    { key: '3', icon: '🔴', label: 'Red Team (Segurança Ofensiva)', command: 'red-team', needsContext: true, description: 'Pensa como atacante — OWASP + MITRE ATT&CK + CVSS 3.1' },
    { key: '4', icon: '🔵', label: 'Blue Team (Hardening)', command: 'blue-team', needsContext: true, description: 'Auditoria defensiva — CIS Controls v8 + NIST CSF 2.0' },
    { key: '5', icon: '💀', label: 'Hacker Ético', command: 'hacker', needsContext: true, description: 'Mindset criminoso → relatório de proteção (sem código malicioso)' },
    { key: '6', icon: '🔧', label: 'Fix Mode (FIXMODE)', command: 'fix', needsContext: false, description: 'Corrige bugs com prova + testes + rollback. Aceita texto, print e áudio' },
];

// Workflow index — shown in the help screen
const WORKFLOWS = [
    { cmd: '/new-project', icon: '🚀', desc: 'Novo projeto do zero — 10 passos (PRD → Arquitetura → TDD → Deploy)' },
    { cmd: '/tdd-implement', icon: '🧪', desc: 'Implementar feature com TDD: testes primeiro, implementação depois' },
    { cmd: '/study-stack', icon: '📚', desc: 'Estudar stack antes de codar — documenta gotchas e versões' },
    { cmd: '/production-review', icon: '🔒', desc: 'Review pré-produção — 8 gates: lint, testes, segurança, observabilidade' },
    { cmd: '/fix-mode', icon: '🔧', desc: 'Fix Mode — Triage → RCA → Patch Mínimo → Testes → Rollback' },
];

// ─── Rendering helpers ────────────────────────────────────────────────────────

/** Hard-clear the terminal (ESC c). Works on Windows, macOS, Linux. */
function cls(): void {
    process.stdout.write('\x1Bc');
}

function renderBanner(): void {
    console.log(chalk.hex(ACCENT).bold(`
  ███████╗████████╗ █████╗ ███████╗███████╗     █████╗ ██╗
  ██╔════╝╚══██╔══╝██╔══██╗██╔════╝██╔════╝    ██╔══██╗██║
  ███████╗   ██║   ███████║█████╗  █████╗      ███████║██║
  ╚════██║   ██║   ██╔══██║██╔══╝  ██╔══╝      ██╔══██║██║
  ███████║   ██║   ██║  ██║██║     ██║         ██║  ██║██║
  ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝     ╚═╝         ╚═╝  ╚═╝╚═╝`));
    console.log(chalk.dim('  Staff Engineer AI Brain — v1.0.0\n'));
}

function renderMenu(selectedKey?: string): void {
    const h = chalk.hex(ACCENT).bold;
    console.log(h('  ┌─────────────────────────────────────────────────────────────┐'));
    console.log(h('  │  ⚡  Selecione um serviço                                    │'));
    console.log(h('  └─────────────────────────────────────────────────────────────┘'));
    console.log('');

    for (const svc of SERVICES) {
        const active = selectedKey === svc.key;
        const prefix = active ? h('  ▶ ') : '    ';
        const key = h(`[${svc.key}]`);
        const label = active ? chalk.white.bold(svc.label) : chalk.white(svc.label);
        const desc = chalk.dim(`  ${svc.description}`);
        console.log(`${prefix}${key}  ${svc.icon}  ${label}`);
        if (active) console.log(`         ${desc}`);
    }

    console.log('');
    console.log(chalk.dim(DIM_LINE));
    console.log(chalk.dim('  Ou descreva sua regra de negócio / prompt em linguagem natural'));
    console.log(chalk.dim('  Digite "?" para ver os workflows disponíveis'));
    console.log('');
}

function renderWorkflows(): void {
    const h = chalk.hex(ACCENT).bold;
    console.log('');
    console.log(h('  ┌─────────────────────────────────────────────────────────────┐'));
    console.log(h('  │  📋  Workflows Disponíveis                                  │'));
    console.log(h('  └─────────────────────────────────────────────────────────────┘'));
    console.log('');

    for (const wf of WORKFLOWS) {
        console.log(`  ${chalk.hex(ACCENT).bold(wf.cmd.padEnd(22))}  ${wf.icon}  ${chalk.white(wf.desc)}`);
    }

    console.log('');
    console.log(chalk.dim(DIM_LINE));
    console.log(chalk.dim('  Use: staff-ai chat "/new-project"  ← instrui a IA a seguir o workflow'));
    console.log(chalk.dim('  Fix Mode: comece sua mensagem com "FIXMODE" para ativar o protocolo'));
    console.log('');
}

/** Re-renders banner + menu with the selected key highlighted. */
function redraw(selectedKey?: string): void {
    cls();
    renderBanner();
    renderMenu(selectedKey);
}

function renderConfirm(label: string): void {
    console.log(`  ${chalk.green('✅')} ${chalk.white.bold(label)}`);
}

function renderStep(stepLabel: string, value?: string): void {
    const arrow = chalk.hex(ACCENT).bold('  ▶ ');
    const val = value ? chalk.hex(HIGHLIGHT)(` ${value}`) : '';
    console.log(`${arrow}${chalk.white.bold(stepLabel)}${val}`);
}

/** Prompts the user with a branded question. Returns the trimmed answer. */
async function prompt(iface: rl.Interface, question: string, defaultVal = ''): Promise<string> {
    const hint = defaultVal ? chalk.dim(` [${defaultVal}]`) : '';
    const q = chalk.hex(ACCENT).bold(`\n  › ${question}`) + hint + chalk.hex(ACCENT)(' › ');
    const answer = await iface.question(q);
    return answer.trim();
}

// ─── Branch handlers ─────────────────────────────────────────────────────────

async function handleChatBranch(iface: rl.Interface, svc: Service, rawInput: string): Promise<{ userPrompt: string }> {
    console.log('');
    renderStep('Para o Staff Engineer Brain, descreva sua necessidade:');
    const answer = await prompt(iface, 'Regras de negócio / prompt');
    const userPrompt = answer || rawInput;

    redraw(svc.key);
    renderConfirm(`${svc.icon}  ${svc.label} selecionado`);
    renderStep('Prompt', userPrompt);

    return { userPrompt };
}

async function handleFixBranch(iface: rl.Interface, svc: Service): Promise<{ userPrompt: string }> {
    console.log('');
    console.log(chalk.hex(ACCENT).bold('  ┌─────────────────────────────────────────────────────────────┐'));
    console.log(chalk.hex(ACCENT).bold('  │  🔧  Fix Mode — Protocolo de Correção Segura               │'));
    console.log(chalk.hex(ACCENT).bold('  └─────────────────────────────────────────────────────────────┘'));
    console.log('');
    console.log(chalk.dim('  Suporta: texto / logs / stacktraces / descrição de print / áudio transcrito'));
    console.log(chalk.dim('  Exemplos:'));
    console.log(chalk.dim('    "O endpoint /api/users retorna 500 após deploy de ontem"'));
    console.log(chalk.dim('    "[print] Tela branca no mobile, sem log no console"'));
    console.log(chalk.dim('    "[log] TypeError: Cannot read properties of undefined"'));
    console.log('');

    renderStep('Descreva o bug (texto, log, stacktrace, print ou áudio transcrito):');
    const answer = await prompt(iface, 'Descrição do problema');

    // Auto-prefix with FIXMODE if not already present
    const userPrompt = answer.startsWith('FIXMODE')
        ? answer
        : `FIXMODE ${answer}`;

    redraw(svc.key);
    renderConfirm(`${svc.icon}  ${svc.label} ativado`);
    renderStep('Bug', answer);

    return { userPrompt };
}

async function handleQaBranch(iface: rl.Interface, svc: Service): Promise<{ contextPath: string; testsPath: string }> {
    console.log('');
    renderStep('Informe o caminho do código-fonte:');
    const srcAns = await prompt(iface, 'Caminho do código', './src');
    const contextPath = srcAns || './src';

    redraw(svc.key);
    renderConfirm(`${svc.icon}  ${svc.label} selecionado`);
    renderStep('Código', contextPath);

    renderStep('Informe o caminho dos testes:');
    const testAns = await prompt(iface, 'Caminho dos testes', './tests');
    const testsPath = testAns || './tests';

    redraw(svc.key);
    renderConfirm(`${svc.icon}  ${svc.label} selecionado`);
    renderStep('Código', contextPath);
    renderStep('Testes', testsPath);

    return { contextPath, testsPath };
}

async function handleContextBranch(iface: rl.Interface, svc: Service): Promise<{ contextPath: string }> {
    console.log('');
    renderStep('Informe o caminho do projeto a analisar:');
    const pathAns = await prompt(iface, 'Caminho do projeto', './src');
    const contextPath = pathAns || './src';

    redraw(svc.key);
    renderConfirm(`${svc.icon}  ${svc.label} selecionado`);
    renderStep('Projeto', contextPath);

    return { contextPath };
}

// ─── Main wizard ─────────────────────────────────────────────────────────────

/**
 * Full interactive wizard decision tree.
 * Clears and redraws the terminal at each step to show confirmed selections.
 *
 * Special inputs:
 *   "?" → shows the workflow index before asking again.
 *   FIXMODE prefix → auto-routes to Fix Mode protocol.
 *
 * [BR-09] → [TECH-11]: Guided decision tree with ora spinner before AI generation.
 */
export async function runWizard(): Promise<WizardResult> {
    redraw();

    const iface = rl.createInterface({ input, output });

    // ── Step 1: Service selection ───────────────────────────────────────────────
    let rawInput = await prompt(iface, 'Opção (0–6), "?" para workflows, ou texto livre');

    // Handle workflow index request
    if (rawInput === '?') {
        cls();
        renderBanner();
        renderWorkflows();
        rawInput = await prompt(iface, 'Opção (0–6) ou texto livre');
    }

    // Auto-detect FIXMODE keyword prefix → route to fix
    if (rawInput.toUpperCase().startsWith('FIXMODE')) {
        const svc = SERVICES.find(s => s.command === 'fix')!;
        redraw(svc.key);
        renderConfirm(`${svc.icon}  ${svc.label} ativado (palavra-chave detectada)`);
        renderStep('Bug', rawInput);
        iface.close();
        console.log('');
        const spinner = ora({ text: chalk.hex(ACCENT).bold('Analisando com FIXMODE...'), spinner: 'dots', color: 'red' }).start();
        return { command: 'fix', contextPath: './src', testsPath: './tests', userPrompt: rawInput, spinner };
    }

    const svc = SERVICES.find(s => s.key === rawInput);

    let command = 'chat';
    let contextPath = './src';
    let testsPath = './tests';
    let userPrompt = '';

    redraw(svc?.key);

    // ── Step 2: Per-service branching ──────────────────────────────────────────
    if (svc) {
        renderConfirm(`${svc.icon}  ${svc.label} selecionado`);
        command = svc.command;

        if (svc.command === 'chat') {
            ({ userPrompt } = await handleChatBranch(iface, svc, rawInput));
        } else if (svc.command === 'fix') {
            ({ userPrompt } = await handleFixBranch(iface, svc));
        } else if (svc.command === 'qa') {
            ({ contextPath, testsPath } = await handleQaBranch(iface, svc));
        } else {
            ({ contextPath } = await handleContextBranch(iface, svc));
        }
    } else {
        // Free-form text → Chat mode (unless starts with FIXMODE, handled above)
        userPrompt = rawInput;
        redraw('0');
        renderConfirm('💬  Chat / Staff Engineer Brain selecionado (prompt livre)');
        renderStep('Prompt', userPrompt);
    }

    iface.close();

    // ── Step 3: Start spinner — stops on first AI token (see ui.ts) ────────────
    console.log('');
    const spinner = ora({
        text: chalk.hex(ACCENT).bold('Gerando com IA...'),
        spinner: 'dots',
        color: 'red',
    }).start();

    return { command, contextPath, testsPath, userPrompt, spinner };
}
