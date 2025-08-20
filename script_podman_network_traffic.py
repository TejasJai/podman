import os

proj_dir = "./"

container_file = os.path.join(proj_dir, "container.txt")

print("Project directory path: %s" % proj_dir)

cmd = "podman ps --quiet | xargs -I {} podman inspect --format '{{}}:Prots={{.NetworkSettings.Ports}}'"
print("[root@sqredhat1 admin]# %s" % cmd)
os.system(cmd)

print("DONE EXECUTING COMMANDS")
