# Contributing to MathProofs

[Home](README.md) · [Problem index](conjectures/README.md) · [Proof guide](catalog/PROOF_GUIDE.md) · [Open issues](https://github.com/farilyaz/MathProofs/issues)

You can contribute by checking a calculation, explaining a proof step, finding an earlier reference or writing code. A precise report is useful even if you haven't found a fix.

## First check

If you already have a checkout, run this from its root with Python 3.10 or newer. No packages or Lean installation are needed.

```sh
python3 -B scripts/check_quick.py
```

This checks documentation links, the eight-weight example and 56 small array cases. It stops on the first error. [Report a failed check](https://github.com/farilyaz/MathProofs/issues/new?template=replay.yml) or [send a proof correction](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml).

## Pick a starting point

| If you enjoy… | Try this |
| --- | --- |
| Reading proofs | Follow a [Searles flip](conjectures/searles-counterexample/README.md) from subset sums to a chamber wall. Identify any step that needs more detail. |
| Python | Compare [direct enumeration](conjectures/balanced-binary-arrays/verify_small_arrays.py) with the [array counter](conjectures/balanced-binary-arrays/search_arrays.py). |
| Lean | Start with the [eight-weight certificate](conjectures/searles-counterexample/SearlesCertificate.lean) and the [replay instructions](README.md#verify-a-result). |
| Literature review | Check a claim against the original statement. Link the paper, theorem number and any difference in hypotheses. |

Browse [good first issues](https://github.com/farilyaz/MathProofs/issues?q=is%3Aopen+is%3Aissue+label%3A%22good+first+issue%22) or [requests for help](https://github.com/farilyaz/MathProofs/issues?q=is%3Aopen+is%3Aissue+label%3A%22help+wanted%22). Check the discussion before starting a lengthy search so others can coordinate with you.

## Reproduce a result

From the repository root, choose one command. These checks use Python 3.10+ and the standard library.

| Command | What to look for |
| --- | --- |
| `python3 -B conjectures/searles-counterexample/verify.py` | 256 distinct sums, 35 flips and 35 facets |
| `python3 -B conjectures/balanced-binary-arrays/verify_small_arrays.py` | Agreement on 56 labelled-array cases |
| `python3 -B conjectures/subset-count-growth/verify_seed.py` | Seed degree 569927 and minimum interior margin 5 |
| `python3 -B conjectures/triangular-word/verify_windows.py` | Phase bounds and 33,181 intervals in each window |

The last two commands check finite inputs to analytic arguments. Read the linked proofs in the [guide](catalog/PROOF_GUIDE.md#recursive-sequences) for the infinite steps.

To [report a finding](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml), include the file or theorem, commit from `git rev-parse HEAD`, command, environment and relevant output. For a mathematical objection, give the first step in doubt and a small example if possible.

## Submit a change

1. [Fork MathProofs](https://github.com/farilyaz/MathProofs/fork), then start a branch in your fork. Replace `YOUR-USERNAME` with your GitHub username.

   ```sh
   git clone https://github.com/YOUR-USERNAME/MathProofs.git
   cd MathProofs
   git switch -c explain-a-flip
   ```

2. Keep each change focused. Put proof notes, code and small witnesses together in `conjectures/<topic>/`. For a new topic, link its README from the [index](conjectures/README.md).
3. Run `python3 scripts/check_docs.py` from the root to check the main navigation links and topic index. This also runs on every pull request. Run the relevant proof checks and inspect `git diff`. Keep build output, local environments and unrelated search checkpoints out of the commit.
4. Commit the intended files, push your branch and open a pull request to `farilyaz/MathProofs:main`. Link any related issue and include the commands and outcomes. Documentation changes can describe the links or calculations checked.

For example, after editing the Searles explanation in your fork, review the staged diff before committing.

```sh
git add conjectures/searles-counterexample/README.md
git diff --cached
git commit -m "Explain the Searles comparison between 396 and 402"
git push -u origin HEAD
```

[Compare your branch with main](https://github.com/farilyaz/MathProofs/compare) using **compare across forks** and select your branch.

## What reviewers need

- **Proofs and corrections** — State the hypotheses and conclusion. Credit earlier work and distinguish an independent verification from a new claim.
- **Counterexamples** — Include the witness, verify every hypothesis and show the exact failed inequality or conclusion.
- **Searches** — Record the range, exclusions, stopping rule and seed where applicable. Explain why an exhaustive search covers its stated domain. A finite search alone leaves the unrestricted problem open.
- **Formal certificates** — Name the declarations checked and identify any remaining argument outside Lean.

Contributions use the repository's [MIT license](LICENSE). Credit collaborators and link sources for reused material.
