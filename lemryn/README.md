# Lemryn

Review a Lean 4 proof against the original theorem. Follow local dependencies to unresolved placeholders, changed definitions or unexpected axioms.

## Try it

Use a shell with Git, Node.js 20+ and npm. The first CLI call downloads Lemryn from [the upstream repository](https://github.com/erangeles/lemryn-action). No Lemryn account is required.

In a Lean Git checkout, ask Claude Code to perform a read-only review.

> Use Lemryn to find an open theorem. Show me its original claim, pinned revision and first unresolved dependency. Leave the checkout unchanged.

For a demonstration without a repository, run `npx --yes github:erangeles/lemryn-action#v0.6.17 demo`. In the first example, a helper still uses `sorry` even though the target has a proof.

## Verification and sharing

Source review alone cannot verify a proof. Only authorize Lake and Lean execution in a trusted project. Runs stay local by default. Preview optional summaries before explicitly enabling sync.

[Walkthrough](https://www.lemryn.com/tutorials/hidden-sorry) · [CLI reference](https://docs.lemryn.com/cli#agent) · [MIT license](LICENSE)

## Install from the upstream marketplace

```text
/plugin install lemryn --marketplace erangeles/lemryn-action
```
