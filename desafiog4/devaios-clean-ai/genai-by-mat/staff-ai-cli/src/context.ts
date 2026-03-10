import fs from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

// ─── Constants (module-level — allocated once, not per-call) ──────────────────

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const SKILL_BUNDLED_PATH = path.resolve(__dirname, '../resources/SKILL.md');
const AKITA_BUNDLED_PATH = path.resolve(__dirname, '../resources/AKITA.md');
const AGI_BUNDLED_PATH = path.resolve(__dirname, '../resources/AGI-KNOWLEDGE.md');
const MATH_PHYSICS_BUNDLED_PATH = path.resolve(__dirname, '../resources/MATH-PHYSICS.md');
const LEARNING_LADDER_BUNDLED_PATH = path.resolve(__dirname, '../resources/LEARNING-LADDER.md');
// [BR-NEW] → [TECH-17]: AI Code Review patterns + Prompt Engineering loaded as core knowledge
const AI_REVIEW_BUNDLED_PATH = path.resolve(__dirname, '../resources/ai-code-review-patterns.md');
const PROMPT_ENG_BUNDLED_PATH = path.resolve(__dirname, '../resources/prompt-engineering.md');

const SKILL_FALLBACK = 'You are a Staff Engineer AI Brain. Execute EXACTLY what was asked. No more, no less.';
const AKITA_FALLBACK = 'You are a Staff Engineer reviewer. Review the code for correctness, security, and best practices.';


/** Maximum bytes per file. Files above this limit are skipped to protect the LLM context window. */
const MAX_FILE_SIZE_BYTES = 500 * 1024; // 500 KB

const ALLOWED_EXTENSIONS = new Set([
    '.ts', '.tsx', '.js', '.jsx', '.mjs', '.cjs',
    '.py', '.java', '.go', '.rs', '.cs', '.rb', '.php',
    '.json', '.yaml', '.yml', '.toml', '.env.example',
    '.sql', '.graphql', '.prisma',
    '.md', '.txt',
]);

const IGNORED_DIRS = new Set([
    'node_modules', 'dist', 'build', '.git', '.next', '.vscode', 'out',
    '__pycache__', '.venv', 'coverage', '.turbo', 'tmp',
]);

const IGNORED_FILES = new Set([
    'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'bun.lockb',
]);

function isAllowedFile(fileName: string): boolean {
    if (fileName === '.env.example') {
        return true;
    }

    return ALLOWED_EXTENSIONS.has(path.extname(fileName).toLowerCase());
}

// ─── Public API ───────────────────────────────────────────────────────────────

/**
 * Loads the full system prompt: SKILL.md (engineering rules) + AGI-KNOWLEDGE.md
 * (AI science) + MATH-PHYSICS.md (math & physics foundations).
 *
 * Priority: STAFF_SKILL_PATH env var → bundled resources → minimal fallback.
 * [BR-01] → [TECH-01]: Custom skill path override via environment variable.
 * [BR-11] → [TECH-16]: Scientific knowledge bases auto-injected alongside rules.
 */
export async function loadSkillPrompt(): Promise<string> {
    const envPath = process.env.STAFF_SKILL_PATH;

    // Load primary SKILL.md
    let skill: string;
    if (envPath && existsSync(envPath)) {
        skill = await fs.readFile(envPath, 'utf-8');
    } else if (existsSync(SKILL_BUNDLED_PATH)) {
        skill = await fs.readFile(SKILL_BUNDLED_PATH, 'utf-8');
    } else {
        skill = SKILL_FALLBACK;
    }

    /** Safe non-blocking reader — returns empty string if file is missing. */
    const safeRead = (p: string) => existsSync(p) ? fs.readFile(p, 'utf-8') : Promise.resolve('');

    // Load supplementary knowledge bases in parallel (non-blocking if missing)
    // [BR-11] → [TECH-16]: Scientific + engineering knowledge auto-injected
    // [BR-NEW] → [TECH-17]: AI code-review patterns + prompt engineering strategies
    const [agi, mathPhysics, ladder, aiReview, promptEng] = await Promise.all([
        safeRead(AGI_BUNDLED_PATH),
        safeRead(MATH_PHYSICS_BUNDLED_PATH),
        safeRead(LEARNING_LADDER_BUNDLED_PATH),
        safeRead(AI_REVIEW_BUNDLED_PATH),
        safeRead(PROMPT_ENG_BUNDLED_PATH),
    ]);

    const extras = [agi, mathPhysics, ladder, aiReview, promptEng].filter(Boolean).join('\n\n---\n\n');
    return extras ? `${skill}\n\n---\n\n${extras}` : skill;
}

/**
 * Loads a resource prompt file.
 * Generic loader reused for AKITA.md, FIXMODE.md, and future resources.
 *
 * Priority: env var (envKey) → bundled file (bundledRelPath) → fallback string.
 * [BR-10] → [TECH-13]: Método Akita reviewer + Fix Mode system prompts.
 *
 * @param envKey        - optional env var name that overrides the path
 * @param bundledRelPath - path relative to src/ for the bundled file
 * @param fallback       - fallback string if neither env nor bundled file exist
 */
export async function loadAkitaPrompt(
    envKey = 'STAFF_AKITA_PATH',
    bundledRelPath = '../resources/AKITA.md',
    fallback = AKITA_FALLBACK
): Promise<string> {
    const envPath = process.env[envKey];
    const bundledAbs = path.resolve(__dirname, bundledRelPath);

    if (envPath && existsSync(envPath)) {
        return fs.readFile(envPath, 'utf-8');
    }

    if (existsSync(bundledAbs)) {
        return fs.readFile(bundledAbs, 'utf-8');
    }

    return fallback;
}

/**
 * Recursively reads source code files from a directory and formats them for
 * LLM context injection. Skips binary files, lock files, and oversized files.
 *
 * [BR-01] → [TECH-05]: Prevents token overflow by enforcing file size limits.
 *
 * @param contextPath - Absolute or relative path to the project directory.
 * @param maxFiles    - Maximum number of files to include (default: 30).
 */
export async function loadCodeContext(contextPath: string, maxFiles = 30): Promise<string> {
    const rootAbs = path.resolve(contextPath);

    if (!existsSync(rootAbs)) {
        return `[Context: path "${contextPath}" not found]`;
    }

    const files: Array<{ rel: string; content: string }> = [];

    async function walk(dir: string): Promise<void> {
        if (files.length >= maxFiles) return;

        let entries;
        try {
            entries = await fs.readdir(dir, { withFileTypes: true });
        } catch {
            return; // Silently skip unreadable directories
        }

        entries.sort((left, right) => left.name.localeCompare(right.name));

        for (const entry of entries) {
            if (files.length >= maxFiles) break;

            if (entry.isDirectory()) {
                if (!IGNORED_DIRS.has(entry.name)) {
                    await walk(path.join(dir, entry.name));
                }
                continue;
            }

            const isAllowedExt = isAllowedFile(entry.name);
            const isIgnoredFile = IGNORED_FILES.has(entry.name);

            if (!isAllowedExt || isIgnoredFile) continue;

            const fullPath = path.join(dir, entry.name);

            try {
                const { size } = await fs.stat(fullPath);
                if (size > MAX_FILE_SIZE_BYTES) continue; // Skip oversized files

                const content = await fs.readFile(fullPath, 'utf-8');
                files.push({ rel: path.relative(rootAbs, fullPath), content });
            } catch (err) {
                // [B-02 fix] Log skipped files for observability — non-blocking
                process.stderr.write(`[STAFF-AI] Skipped unreadable file: ${fullPath} — ${(err as Error).message}\n`);
            }
        }
    }

    await walk(rootAbs);

    if (files.length === 0) {
        return `[Context: no readable source files found in "${contextPath}"]`;
    }

    return files
        .map(f => `### FILE: ${f.rel}\n\`\`\`\n${f.content}\n\`\`\``)
        .join('\n\n');
}
