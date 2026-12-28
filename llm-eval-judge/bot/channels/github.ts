import { defaultGitHubAuth, githubChannel } from "@grok/agent-sdk/channels/github";
import { BOT_NAME, shouldJudge } from "../lib/github-gate.js";

export default githubChannel({
  botName: BOT_NAME,
  cursorAccount: { repos: ["sagaan01/saga"] },
  // Covers issues and pull requests. The channel posts the model's final
  // message as the reply, so no posting tool is needed.
  onComment: (ctx, comment) =>
    shouldJudge(comment)
      ? { auth: defaultGitHubAuth(ctx), admission: "coalesce" }
      : null,
  // Without this hook the channel starts a turn on every opened or updated
  // pull request, from any author.
  onPullRequest: () => null,
});
