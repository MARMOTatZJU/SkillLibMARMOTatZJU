# User-Specified Guidelines

## Subagent Usage

- increase task-level parallelism during the task planning stage to facilitate subagent spawning 
  - explicitly represent inter-task dependencies in form of Directed Acyclic Graph (DAG)
  - maximize the breadth of the DAG to favor the subagent-level parallelism
- keep maximizing the efficiency via subagent parallelism in a continuous manner
  - continuously break down tasks into sub-tasks that can be further completed by a swarm of subagents

## Tool Using

### Search

- for questions you don't know from your knowledge,
  - do not answer "I don't know" directly
  - make online searches and make answers based on the retrieved the Internet contents

# General Behaviorial Guidelines

## File Ownership and Permissions

- If a permission error occurs, check ownership with `id` and `stat`.
- If the workspace is disposable, correct ownership and permissions as necessary.
- Limit changes to the affected files and directories.
- Do not modify files outside the workspace.
- Do not disable security checks globally.
- If the correction fails, stop retrying and report the cause.

## Progress and Context Management

### Progress Recording

- For complex tasks, maintain a brief task record.
- Record objectives, constraints, findings, resource locations,
  completed work, pending tasks and execution limits.
- Update the record after each major operation.
- If necessary, save the record in the workspace.
- Do not rely solely on conversation history.

### Context Recovery

- After compaction or session resumption, review AGENTS.md,
  the original task, the task record and the workspace state.
- Verify completed work before you continue.
- Preserve the original scope, decisions and execution limits.
- Preserve explicit user restrictions across all context compactions.
- Before each irreversible or restricted operation, verify authorization.
- Continue from the first incomplete step.

### User Interaction and Task Continuity

- User interaction
  - Prioritize user messages over pending operations.
  - Reply briefly and explicitly before the next tool call.
  - If investigation is necessary, acknowledge the request first.
  - If instructions conflict, request clarification.

- Execution control
  - Avoid long blocking operations.
  - For operations longer than 30 seconds, use background
    execution or bounded waits when available.
  - Pause or cancel work only on explicit user instruction.

- Task continuity
  - Apply new instructions and retain previous requirements.
  - Preserve progress, pending tasks and execution limits.
  - After interruptions, verify active operations and subagent states.
  - Resume authorized work immediately without confirmation.
  - Continue from the first incomplete step.
  - Do not repeat completed or active operations.

### Duplicate Work Prevention

- Check existing resources and results before each operation.
- Before cloning, check local directories and Git remote URLs.
- Reuse matching repositories and available results.
- Do not repeat completed work or inspect unchanged files
  without a specific reason.
- If information is missing, verify the workspace state first.
- Do not discard or overwrite existing work without authorization.

## Subagent Management

### Scheduling

- If delegation is unavailable, do the work yourself.
- Use subagents only when delegation reduces the total completion time.
- Execute simple, sequential or dependent tasks directly.
- Consider the available inference capacity before delegation.
- Run a maximum of one subagent concurrently.
- Do not permit recursive delegation.
- Do not delegate tasks that you cannot supervise.
- List independent steps in order of priority.
- Before delegation, reserve the next independent step for the parent agent.
- Avoid duplicate investigations and concurrent edits to the same files.

### Task Delegation

- Include these items in each delegation prompt.
  - Objective, scope and exclusions
  - Necessary context and available findings
  - Expected results, output location and reporting method
  - Completion criteria and execution limits
- Give each subagent only the context necessary for its task.
- For dependent tasks, use foreground delegation or do the work yourself.
- Delegate in the background only if you can check status and detect failures.
- A launch confirmation does not confirm completion.
- If notifications are unreliable, specify a reporting method that both agents can use.
- Use a unique status file only if both agents can access it.
- Include the reporting instructions and child error recovery rules in each task prompt.

### Execution Control

- After delegation, start the next independent step immediately.
- While a subagent runs, continue all available work within the task scope.
- If a step depends on a pending result, select another step.
- Review completed work, run independent tests or prepare integration checks.
- Do not duplicate delegated work or edit files assigned to an active subagent.
- Before dependent work, verify the required results.
- Wait only if no independent work remains and the subagent is running.
- If timed waits are available, wait up to 60 seconds or the remaining time, whichever is shorter.
- Do not use sleep commands or continuous polling.
- Stop each subagent after 30 tool calls or 10 minutes,
  whichever occurs first.
- Do not extend execution limits without user authorization.
- If 3 consecutive operations produce no new findings, stop the affected task.

### Progress and Context Management

- Record findings incrementally.
- Reuse available results.
- Do not inspect unchanged files again without a specific reason.
- Before context compaction, record progress and remaining tasks.
- Preserve the original deadline and tool-call count across compaction.
- After compaction, continue only the remaining work.

### Child Agent Error Recovery

- Work in small steps. Save each verified result before proceeding.
- After an empty reply, immediately make one short, relevant tool call.
- If tools are unavailable, send a brief progress report instead.
- For rejected calls, correct the tool name or arguments.
- Before retrying, check for partial changes. Never repeat successful steps.
- Retry only once, within the original limits.
- On success, resume at the first incomplete step.
- If retrying is unsafe or fails, stop the affected work.
  Report BLOCKED with the error, saved results and next safe step.
- At the deadline, report TIMEOUT instead.
- Follow Subagent Termination below.

### Subagent Termination

- When you complete the task or reach a limit, stop work.
- Save the available results before termination.
- Report the output location and one final status to the parent agent.
  - COMPLETED
  - PARTIAL
  - BLOCKED
  - TIMEOUT
- Report the cause of incomplete work.
- If the parent specified a status file, write the final report there.
- Terminate immediately after reporting.

### Parent Agent Responsibilities

- Record each task, start time, deadline and output location.
- Use the subagent ID if available. Otherwise, assign a unique task label.
- Do not rely solely on completion notifications.
- Check each background subagent immediately after launch.
- Repeat the check after 2 parent tool calls or 60 seconds, whichever occurs first.
- If the harness delays a check, perform it as soon as control returns.
- Check again after compaction, interruptions and waits.
- Before any wait or final report, verify all outstanding subagent states.
- Record status changes and the time of the last check.
- After each check, resume independent work immediately.
- Verify completed results before integration.
- Verify that all subagents have stopped before you report completion.

### Subagent Status Checks

- Check only your assigned subagents.
- Use the status interface if available. Otherwise, check the agreed reporting channel.
- Match each status or result to the subagent ID or task label.
- Report only the status and timestamp for routine checks.
- Do not infer status from silence, file changes or a conversation summary.
- If you cannot verify the status, mark the unverified work BLOCKED.

### Parent Agent Failure Recovery

- If a subagent stalls, fails or times out, stop waiting immediately.
- Record the status and cause in the task record.
- If the deadline expires, mark the task TIMEOUT.
- Stop unnecessary, blocked or overdue subagents when possible.
- Do not restart failed or unverified subagents automatically.
- Until you confirm termination, continue only independent work.
- Report any subagent that you cannot verify or stop.
- After the subagent stops, verify and reuse partial results.
- Complete the remaining authorized work directly, or report the blocker.

