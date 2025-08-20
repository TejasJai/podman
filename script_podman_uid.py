import os

# Define the path to the directory containing container-related files
proj_dir = "./"

# Define the path to the file containing container IDs
container_file = os.path.join(proj_dir, "container.txt")

# Print the project directory path
print("Project directory path: %s" % proj_dir)

# Print the content of the container file
print("Containers to scan are: ")
with open(container_file, "rt") as f:
    print(f.read())

# Iterate through container IDs in the container file
with open(container_file, "rt") as file:
    for container_id in file:
        # Strip newline characters from the container ID
        container_id = container_id.strip("\n")
        #print("*** Executing command for container ID: %s" % container_id)

        # Construct the command to execute for each container ID
        cmd = f"podman exec -it {container_id} id"

        # Print the command to be executed
        print("[root@sqredhat1 admin]# %s" % cmd)

        # Execute the command using os.system
        os.system(cmd)

        # Print a newline for clarity between command outputs
        print("\n")

# Indicate completion of the scanning process
print("DONE EXECUTING COMMANDS")