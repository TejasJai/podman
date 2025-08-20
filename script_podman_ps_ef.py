import os

proj_dir = "./"

container_file = os.path.join(proj_dir, "container.txt")

print("Project directory path: %s" % proj_dir)

#print("Containers to scan are: ")
#with open(container_file, "rt") as f:
#    print(f.read())

with open(container_file, "rt") as file:
    for container_id in file:
        container_id = container_id.strip("\n")
        #print("*** Executing command for container ID: %s" % container_id)
        #cmd = f"podman exec {container_id} ps -ef"
        cmd = f"podman exec {container_id} java -version"
        print("[root@sqredhat1 admin]# %s" % cmd)
        #cmd1 = f"podman exec {container_id} java --version"
        #print("[root@sqredhat1 admin]# %s" % cmd1)
        os.system(cmd)
        print("\n")

print("DONE EXECUTING COMMANDS")
