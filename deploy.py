import subprocess

def deploy():
    print("Initializing Terraform...")
    subprocess.run(["terraform", "init"])
    print("Planning Terraform deployment...")
    subprocess.run(["terraform", "plan"])
    print("Applying Terraform configuration...")
    subprocess.run(["terraform", "apply", "-auto-approve"])

if __name__ == "__main__":
    deploy()