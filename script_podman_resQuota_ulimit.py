import os

proj_dir = "./"
container_file = os.path.join(proj_dir, "container.txt")

print("Project directory path: %s" % proj_dir)

with open(container_file, "rt") as file:
    for container_id in file:
        container_id = container_id.strip("\n")
        cmd = f"podman inspect --format '{{{{.HostConfig.Ulimits}}}}' {container_id}"
        print("[root@sqredhat1 admin]# %s" % cmd)
        os.system(cmd)
        print("\n")

print("DONE EXECUTING COMMANDS")

