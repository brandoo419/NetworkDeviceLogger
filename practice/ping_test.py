import subprocess

ip =input("Enter IP address:")

result = subprocess.run(
    ["ping","-c","4",ip],
    capture_output=True,
    text=True
)


if result.returncode ==0:
    print("✅ Device is UP")

else:
    print("❌Device is DOWN")
    
