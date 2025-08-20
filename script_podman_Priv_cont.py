import os

# Define the path to the directory containing container-related files
proj_dir = "./"

# Define the path to the file containing container IDs
container_file = os.path.join(proj_dir, "container.txt")

# Print the project directory path
print("Project directory path: %s" % proj_dir)

# Print the content of the contar file
print("Containers to scan are: ")
with open(container_file, "rt") as f:
    print(f.read())

with open(container_file, "rt") as file:
    for container_id in file:
        container_id = container_id.strip("\n")
        #print("*** Executing command for container ID: %s" % container_id)
        cmd = f"podman exec -it {container_id} ls /dev"
        print("[root@sqredhat1 admin]# %s" % cmd)
        os.system(cmd)
        print("\n")

print("DONE EXECUTING COMMANDS")
