import {
  type GitHubComment,
  shouldDispatchGitHubComment,
} from "@grok/agent-sdk/channels/github";

export const BOT_NAME = "llm-eval-judge";

/**
 * The watched repository is public, so anyone can comment on it. Only these
 * GitHub logins (lowercase) can start a model turn.
 */
export const ALLOWED_AUTHORS: ReadonlySet<string> = new Set(["sagaan01"]);

export function shouldJudge(comment: GitHubComment): boolean {
  const login = comment.author?.login.toLowerCase();
  if (login === undefined || !ALLOWED_AUTHORS.has(login)) {
    return false;
  }
  return shouldDispatchGitHubComment({
    body: comment.body,
    author: comment.author,
    botName: BOT_NAME,
  });
}
