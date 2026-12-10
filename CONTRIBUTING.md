# Contributing to MathProofs

Independent replays, proof reviews, corrections, and research contributions are welcome. You can help without writing Lean or opening a pull request.

## Where to start

- **Replay a result.** The [Searles counterexample](conjectures/searles-counterexample/README.md#verify-it-yourself) has a quick Python check and a Lean certificate. Share the commit, command, and output in an issue so other readers can reproduce your check.
- **Review the mathematics.** Point to the exact statement or proof step. A worked example, a missing hypothesis, or a second proof is useful even if you have no code changes.
- **Improve a verifier or explanation.** Small changes to setup instructions, examples, documentation, or existing checks are welcome.
- **Propose a result or search.** Include the exact statement, its original source, and the scope of your evidence. For a counterexample, provide the witness and a replay command.

[Open a contribution or review issue](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml) or [browse existing issues](https://github.com/farilyaz/MathProofs/issues).

## Sending a pull request

Fork the repository and make a focused change. Keep a result, its supporting notes, and its replay commands together under the relevant folder in `conjectures/`. In your pull request, explain what changed, what was checked, and what remains open. Link sources and credit earlier work where relevant.

For changes to the Searles result, run the applicable checks from the repository root:

```sh
python3 conjectures/searles-counterexample/verify.py
lake build
lake env leanchecker SearlesCertificate
```

The [proof page](conjectures/searles-counterexample/README.md#verify-it-yourself) includes setup and expected output. GitHub runs the same certificate checks for changes to the proof or its verification files.
