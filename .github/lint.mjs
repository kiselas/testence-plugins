import {runLint, LintConsoleReporter} from '@microsoft/vally';
const result = await runLint({rootPath: process.argv[2]});
await new LintConsoleReporter({verbose:true, stream:process.stdout}).report(result);
if(!result.passed) process.exitCode = 1;
