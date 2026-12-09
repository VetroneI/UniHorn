from importlib.metadata import version

def main():
    app_version = version("unihorn-sensor")
    
    print(f"""UniHorn Sensor
Version: v{app_version}
MCP Network Detection and Monitoring""")
