import chalk from 'chalk';
import type { Ora } from 'ora';

// ─── Constants ────────────────────────────────────────────────────────────────

const ACCENT = '#e94560';
const DIVIDER = chalk.dim('─'.repeat(60));

// ─── Public API ───────────────────────────────────────────────────────────────

/** Branded section header printed after the wizard completes. */
export function printHeader(providerLabel: string, mode = 'Staff Engineer Brain'): void {
    console.log('');
    console.log(
        chalk.bgHex('#1a1a2e').hex(ACCENT).bold(` ⚡ STAFF AI — ${mode} `) +
        chalk.dim(` │ ${providerLabel}`)
    );
    console.log(DIVIDER);
}

/**
 * Streams LLM tokens to stdout, stops the ora spinner on the first token,
 * AND accumulates the full text so it can be passed to a second-pass reviewer.
 *
 * Returns the full accumulated output string.
 *
 * [BR-09] → [TECH-12]: Spinner stops on first token — no interleaving.
 * [BR-10] → [TECH-15]: Accumulated output feeds the Método Akita review pass.
 */
export async function streamWithSpinner(stream: AsyncIterable<string>, spinner: Ora): Promise<string> {
    let isFirstToken = true;
    let accumulated = '';

    for await (const token of stream) {
        if (isFirstToken) {
            spinner.stop();
            spinner.clear();
            console.log(DIVIDER);
            isFirstToken = false;
        }
        process.stdout.write(token);
        accumulated += token;
    }

    // Always print a trailing newline + divider for clean readability
    if (!isFirstToken) {
        console.log('');
        console.log(DIVIDER);
    } else {
        // Stream was empty — stop spinner gracefully
        spinner.warn(chalk.yellow('A IA não retornou nenhum conteúdo.'));
    }

    return accumulated;
}

/** Fatal error — prints a branded error and exits with code 1. */
export function printError(message: string): never {
    console.error(chalk.red.bold('\n[STAFF-AI ERROR] ') + chalk.red(message));
    process.exit(1);
}

/** Non-fatal warning — printed without exiting. */
export function printWarning(message: string): void {
    console.warn(chalk.yellow.bold('[WARN] ') + chalk.yellow(message));
}

/** Single horizontal divider. */
export function printDivider(): void {
    console.log(DIVIDER);
}
