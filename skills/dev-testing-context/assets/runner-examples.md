# Runner setup examples

## Register a Docker executor

Create the project runner first. Set `GITLAB_URL` and `TEST_IMAGE` for the project. Obtain `RUNNER_AUTH_TOKEN` from the project runner setup and supply it from a private environment. This snippet assumes a runner installed on the host and a dedicated Docker environment that can use a cached image.

```sh
: "${GITLAB_URL:?Set the GitLab instance URL}"
: "${TEST_IMAGE:?Set the versioned job image}"
: "${RUNNER_AUTH_TOKEN:?Load the runner authentication token}"
gitlab-runner register --non-interactive \
  --url "$GITLAB_URL" \
  --token "$RUNNER_AUTH_TOKEN" \
  --executor docker \
  --docker-image "$TEST_IMAGE" \
  --docker-pull-policy if-not-present
```

Start or restart the installed service through the host's service manager when needed. In the Runner UI, confirm the configured job tags and send one test job.

## Run the runner service in Docker

This example assumes an authorized host where the runner may control Docker. Set `RUNNER_IMAGE` to a versioned GitLab Runner image. Store the runner configuration in a named volume. The Docker socket gives the service access to the host Docker daemon, so use a host and runner scope appropriate for the jobs.

```sh
: "${RUNNER_IMAGE:?Set the versioned GitLab Runner image}"
docker volume create project-runner-config
docker run --rm -it \
  --volume project-runner-config:/etc/gitlab-runner \
  "$RUNNER_IMAGE" register
docker run --detach --name project-runner --restart unless-stopped \
  --volume project-runner-config:/etc/gitlab-runner \
  --volume /var/run/docker.sock:/var/run/docker.sock \
  "$RUNNER_IMAGE"
docker logs --tail 50 project-runner
```

Choose the Docker executor and the job image when registration prompts for them. To stop this service after its jobs finish, use `docker stop project-runner`. The named volume keeps its registration configuration.
