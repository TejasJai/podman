import os

proj_dir = "./"

container_file = os.path.join(proj_dir, "container.txt")

print("Project directory path: %s" % proj_dir)

with open(container_file, "rt") as file:
    for container_id in file:
        container_id = container_id.strip("\n")
        #cmd = f"podman logs {container_id} | egrep --color=always -i 'username=|username =|user=|user =|id=|id ='"
        #cmd = f"podman logs {container_id} | egrep --color=always -i 'access_token|bearer|jwt'"
        #cmd = f"podman logs {container_id} | egrep --color=always -i 'password|passwd|pwd'"
        #cmd = f"podman logs {container_id} | egrep --color=always -i 'token=|tokens=|token =|tokens ='"
        #cmd = f"podman logs {container_id} | egrep --color=always -i 'key=|key =|key:|key :'"
        cmd = f"podman logs {container_id} | egrep --color=always -i 'secret|X-TenentID'"
        print("[root@sqredhat1 admin]# %s" % cmd)
        os.system(cmd)
        print("\n")

print("\nDONE EXECUTING COMMANDS")
