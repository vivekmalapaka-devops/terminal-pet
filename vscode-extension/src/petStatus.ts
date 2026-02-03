import * as vscode from 'vscode';
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

interface PetStatus {
    name: string;
    species: string;
    species_emoji: string;
    mood: string;
    mood_emoji: string;
    alive: boolean;
    stage: string;
    stats: {
        hunger: number;
        happiness: number;
        energy: number;
    };
    warnings: Array<{ type: string; level: string }>;
    age_days: number;
}

export class PetStatusBar implements vscode.Disposable {
    private statusBarItem: vscode.StatusBarItem;
    private pollInterval: NodeJS.Timeout | null = null;
    private context: vscode.ExtensionContext;

    constructor(context: vscode.ExtensionContext) {
        this.context = context;
        this.statusBarItem = vscode.window.createStatusBarItem(
            vscode.StatusBarAlignment.Right,
            100
        );
        this.statusBarItem.command = 'terminal-pet.showPet';
        context.subscriptions.push(this.statusBarItem);
    }

    start() {
        this.refresh();
        const config = vscode.workspace.getConfiguration('terminal-pet');
        const intervalMs = config.get<number>('pollInterval', 60000);

        if (this.pollInterval) {
            clearInterval(this.pollInterval);
        }

        this.pollInterval = setInterval(() => this.refresh(), intervalMs);
    }

    stop() {
        if (this.pollInterval) {
            clearInterval(this.pollInterval);
            this.pollInterval = null;
        }
        this.statusBarItem.hide();
    }

    async refresh() {
        try {
            const config = vscode.workspace.getConfiguration('terminal-pet');
            const pythonPath = config.get<string>('pythonPath', 'python3');

            const { stdout } = await execAsync(`${pythonPath} -m terminalpet status --json`);
            const status: PetStatus = JSON.parse(stdout.trim());

            this.renderStatusBar(status);
        } catch (error: any) {
            if (error.message?.includes('no_pet')) {
                this.statusBarItem.text = '$(question) No Pet';
                this.statusBarItem.tooltip = 'Run "pet new" to adopt a pet';
                this.statusBarItem.backgroundColor = undefined;
            } else {
                this.statusBarItem.text = '$(warning) Pet Error';
                this.statusBarItem.tooltip = `Error: ${error.message}`;
                this.statusBarItem.backgroundColor = new vscode.ThemeColor(
                    'statusBarItem.warningBackground'
                );
            }
        }

        this.statusBarItem.show();
    }

    private renderStatusBar(status: PetStatus) {
        const emoji = status.mood_emoji || status.species_emoji;
        const name = status.name;

        // Check for critical warnings
        const hasCritical = status.warnings.some(w => w.level === 'critical');
        const hasWarning = status.warnings.some(w => w.level === 'warning');

        if (!status.alive) {
            this.statusBarItem.text = `$(alert) ${name} is dead!`;
            this.statusBarItem.backgroundColor = new vscode.ThemeColor(
                'statusBarItem.errorBackground'
            );
        } else if (hasCritical) {
            this.statusBarItem.text = `$(warning) ${emoji} ${name}`;
            this.statusBarItem.backgroundColor = new vscode.ThemeColor(
                'statusBarItem.warningBackground'
            );
        } else if (hasWarning) {
            this.statusBarItem.text = `${emoji} ${name} (!)`;
            this.statusBarItem.backgroundColor = undefined;
        } else {
            this.statusBarItem.text = `${emoji} ${name}`;
            this.statusBarItem.backgroundColor = undefined;
        }

        // Build tooltip
        this.statusBarItem.tooltip = this.buildTooltip(status);
    }

    private buildTooltip(status: PetStatus): vscode.MarkdownString {
        const md = new vscode.MarkdownString();
        md.isTrusted = true;

        md.appendMarkdown(`### ${status.species_emoji} ${status.name}\n\n`);
        md.appendMarkdown(`**Species:** ${status.species}\n\n`);
        md.appendMarkdown(`**Stage:** ${status.stage} (${status.age_days} days old)\n\n`);
        md.appendMarkdown(`**Mood:** ${status.mood_emoji} ${status.mood}\n\n`);

        md.appendMarkdown(`---\n\n`);

        md.appendMarkdown(`| Stat | Value |\n`);
        md.appendMarkdown(`|------|-------|\n`);
        md.appendMarkdown(`| 🍖 Hunger | ${this.statBar(status.stats.hunger)} |\n`);
        md.appendMarkdown(`| 💜 Happiness | ${this.statBar(status.stats.happiness)} |\n`);
        md.appendMarkdown(`| ⚡ Energy | ${this.statBar(status.stats.energy)} |\n`);

        if (status.warnings.length > 0) {
            md.appendMarkdown(`\n---\n\n`);
            md.appendMarkdown(`**⚠️ Warnings:**\n\n`);
            for (const w of status.warnings) {
                const icon = w.level === 'critical' ? '🔴' : '🟡';
                md.appendMarkdown(`- ${icon} ${w.type}: ${w.level}\n`);
            }
        }

        md.appendMarkdown(`\n---\n\n`);
        md.appendMarkdown(`*Click to show pet in terminal*`);

        return md;
    }

    private statBar(value: number): string {
        const filled = Math.round(value / 10);
        const empty = 10 - filled;
        const color = value > 60 ? '🟢' : value > 30 ? '🟡' : '🔴';
        return `${color} ${'█'.repeat(filled)}${'░'.repeat(empty)} ${Math.round(value)}%`;
    }

    dispose() {
        this.stop();
        this.statusBarItem.dispose();
    }
}
