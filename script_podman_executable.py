import os

proj_dir = "./"

container_file = os.path.join(proj_dir, "container.txt")

print("Project directory path: %s" % proj_dir)

with open(container_file, "rt") as file:
    for container_id in file:
        container_id = container_id.strip("\n")
        #print("*** Executing command for container ID: %s" % container_id)
        cmd = rf"podman exec -it {container_id} find / -perm -4000 -type f -exec ls -l {{}} \;"
        print("[root@sqredhat1 admin]# %s" % cmd)
        os.system(cmd)
        print("\n")

print("DONE EXECUTING COMMANDS")
