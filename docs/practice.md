# My practice sheet

**Status: awaiting my own run.** Use a clean working tree and keep the experiment on a local branch.

1. Run the README checks unchanged. Save the command and baseline result.
2. Change only the example local port from 18080 to 18081. Predict which tests will change, then run them.
3. Explain the difference in one sentence before looking at the answer below.
4. Reverse just your experimental edit, rerun the checks and review `git diff`.
5. Add a cropped screenshot in this folder and link it below with the date, commit, observation and one limitation. Keep credentials, account names and private paths out of the picture.

<details><summary>What should happen?</summary>

Only the forwarding assertion should fail. The two HTTP tests use an unrelated temporary port.

</details>

## Personal evidence

No personal run recorded yet.
