# Configure or diagnose a GitLab runner

A GitLab runner requests eligible jobs from GitLab and reports their output and status. Its executor defines where each job runs. The Docker executor creates a job container from the configured image. A containerized runner service and the job container are separate processes with separate images.

Troubleshoot at the stage where the failure occurs. The runner authentication token identifies the runner when it requests work. GitLab supplies a job token for a particular job. The runner uses the job's credentials for permitted actions such as fetching GitLab sources and downloading artifacts. It reports the script output and result to GitLab. A runner can be online while an individual job lacks access to a private dependency.

## Choose the executor

Use the project's existing executor. For a new Linux setup that needs reproducible dependencies, use the Docker executor when the host can run it. Record dependencies in an executor Dockerfile and use a fixed image version or digest. The source uses separate Dockerfiles for the runner service and the job environment.

Consider a host executor when a job must use a specific machine environment. GitLab also offers remote, virtual machine, autoscaling, and Kubernetes executors. Check the supported executors on the installed Runner version. [GitLab executors](https://docs.gitlab.com/runner/executors/)

## Register and start

1. In the project, open **Settings → CI/CD → Runners**. Create a project runner when the project needs one.
2. Set the tags, protected branch access, and untagged-job policy to match the jobs it should serve.
3. Use the runner authentication token from the creation flow. Keep the token and runner configuration private.
4. Register the runner with the instance URL. Select the executor and the default job image. For the source setup, this is a Docker executor.
5. Start the runner service. If it runs in Docker, persist its configuration and use a service container to keep it running.
6. Confirm the runner appears online. Trigger a small job and confirm the assigned runner, checkout, and exit status.

The source example uses a locally built executor image and the `if-not-present` pull policy. Use that policy on a dedicated runner with a versioned image if caching is appropriate. On a shared host, follow the host's policy for private image pulls. See the [runner examples](../assets/runner-examples.md) and [GitLab registration procedure](https://docs.gitlab.com/runner/register/).

If the source's containerized setup cannot start, verify that the runner service is using the configuration it registered. Validate the service image separately from the job image. A cached executor image must be available to the Docker daemon that starts job containers.

## Diagnose a pending or failed job

| Last step that worked | Check next |
| --- | --- |
| GitLab created the job, but it is pending | Check runner scope, status, tags, protected-ref settings, and available slots. |
| A runner accepted the job, but the test script did not start | Inspect executor image pulls, the GitLab connection, repository checkout, and submodule access. |
| The test script started | Inspect its exit code, fixture paths, and reported commit. Run the same script locally when possible. |
| The job ran, but the expected output is missing | Check the artifact paths and whether the job uploaded artifacts after its result. |

When stopping a runner, identify the exact service or container first. Check whether it has active jobs.
