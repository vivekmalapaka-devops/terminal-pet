import * as vscode from 'vscode';
import { PetStatusBar } from './petStatus';

let statusBar: PetStatusBar;

export function activate(context: vscode.ExtensionContext) {
    console.log('Terminal Pet extension activated');

    statusBar = new PetStatusBar(context);

    // Register commands
    context.subscriptions.push(
        vscode.commands.registerCommand('terminal-pet.showPet', () => {
            runPetCommand('');
        }),
        vscode.commands.registerCommand('terminal-pet.feedPet', () => {
            runPetCommand('feed');
        }),
        vscode.commands.registerCommand('terminal-pet.playWithPet', () => {
            runPetCommand('play');
        }),
        vscode.commands.registerCommand('terminal-pet.restPet', () => {
            runPetCommand('rest');
        }),
        vscode.commands.registerCommand('terminal-pet.refresh', () => {
            statusBar.refresh();
        })
    );

    // Start status bar if enabled
    const config = vscode.workspace.getConfiguration('terminal-pet');
    if (config.get<boolean>('showInStatusBar', true)) {
        statusBar.start();
    }

    // Listen for config changes
    context.subscriptions.push(
        vscode.workspace.onDidChangeConfiguration(e => {
            if (e.affectsConfiguration('terminal-pet')) {
                const config = vscode.workspace.getConfiguration('terminal-pet');
                if (config.get<boolean>('showInStatusBar', true)) {
                    statusBar.start();
                } else {
                    statusBar.stop();
                }
            }
        })
    );
}

export function deactivate() {
    statusBar?.dispose();
}

function runPetCommand(command: string) {
    const terminal = vscode.window.createTerminal('Terminal Pet');
    const pythonPath = vscode.workspace.getConfiguration('terminal-pet').get<string>('pythonPath', 'python3');
    terminal.sendText(`${pythonPath} -m terminalpet ${command}`);
    terminal.show();
}
