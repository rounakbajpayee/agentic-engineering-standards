#!/usr/bin/env python3
import os
import re
import subprocess
import sys

def get_tailscale_ip():
    """Get Tailscale IPv4 address if Tailscale is running."""
    try:
        # Run tailscale ip -4 to get the mesh IP address
        result = subprocess.run(
            ["tailscale", "ip", "-4"],
            capture_output=True,
            text=True,
            timeout=2
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception:
        pass
    return None

def find_docker_compose_files(parent_dir):
    """Find all docker-compose.yml files in the sibling directories."""
    compose_files = []
    try:
        # Scan sibling folders (one level up, e.g. Projects/)
        for entry in os.scandir(parent_dir):
            if entry.is_dir() and not entry.name.startswith("."):
                for filename in ["docker-compose.yml", "docker-compose.yaml"]:
                    filepath = os.path.join(entry.path, filename)
                    if os.path.exists(filepath):
                        compose_files.append((entry.name, filepath))
    except Exception as e:
        print(f"Warning scanning for Compose files: {e}", file=sys.stderr)
    return compose_files

def parse_compose_services(filepath):
    """Parse services and ports from a docker-compose.yml file using basic regex."""
    services = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        current_service = None
        ports = []
        
        # Simple indentation-based YAML parsing logic for services and ports
        for line in lines:
            # Check for service declarations (e.g. "  web:")
            service_match = re.match(r"^  ([a-zA-Z0-9_\-]+):", line)
            if service_match:
                if current_service:
                    services.append({"name": current_service, "ports": ports})
                current_service = service_match.group(1)
                ports = []
                continue
                
            # Check for port mappings (e.g. "    - 8000:8000" or "    - \"8000:8000\"")
            port_match = re.search(r"-\s*\"?(\d+):(\d+)\"?", line)
            if port_match and current_service:
                ports.append(f"{port_match.group(1)}->{port_match.group(2)}")
                
        if current_service:
            services.append({"name": current_service, "ports": ports})
            
    except Exception as e:
        print(f"Warning parsing {filepath}: {e}", file=sys.stderr)
        
    return services

def generate_profile(tailscale_ip, docker_services):
    """Generate the profiles/homelab.md content with discovered info."""
    content = []
    content.append("# Profile: Homelab Environment Specifications (Discovered)")
    content.append("\nThis profile maps the generic operational tiers defined in `/core/ENGINEERING_STANDARD.md` to your active local infrastructure.")
    content.append("\n---")
    content.append("\n## 1. Network & Ingress Mapping")
    content.append("\n### LOCAL_PRIVATE (Private Mesh VPN / LAN)")
    
    if tailscale_ip:
        content.append(f"- **Tailscale Mesh IP**: `{tailscale_ip}` (Active)")
    else:
        content.append("- **Tailscale Mesh IP**: *Tailscale command not found or service not running*")
        
    content.append("- **Access Protocol**: Single-factor or cookie-persistent access. Multi-step MFA challenges should be minimized on casual daily-use routes.")
    content.append("- **Ingress Tunnel**: Managed via outbound-only encrypted overlays. Raw port forwarding is disabled.")
    
    content.append("\n---")
    content.append("\n## 2. Active Local Services (Docker Discoveries)")
    
    if docker_services:
        content.append("\nThe following active service configurations were auto-discovered in your projects workspace:")
        for project, services in docker_services:
            content.append(f"\n#### Project: `{project}`")
            for svc in services:
                port_str = f" (Ports: {', '.join(svc['ports'])})" if svc["ports"] else ""
                content.append(f"- Service: `{svc['name']}`{port_str}")
    else:
        content.append("\n*No active docker-compose files discovered in the sibling workspace directories.*")
        
    content.append("\n---")
    content.append("\n## 3. Data Resilience standard")
    content.append("- **Primary Storage**: Local SSD/NVMe volume mounts.")
    content.append("- **Backup Pipeline**: Encrypted offsite backup tool (restic/kopia) targeting offsite Object Storage (Backblaze B2).")
    
    return "\n".join(content) + "\n"

def main():
    print("Starting local homelab profile auto-discovery...")
    
    # 1. Get Tailscale IP
    tailscale_ip = get_tailscale_ip()
    
    # 2. Get docker services in sibling projects
    # We are at Projects/engineering_standards/scripts/discover_homelab.py
    # Sibling projects are in Projects/
    parent_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print(f"Scanning sibling directories in {parent_dir} for Docker services...")
    
    compose_files = find_docker_compose_files(parent_dir)
    docker_services = []
    
    for project, filepath in compose_files:
        services = parse_compose_services(filepath)
        if services:
            docker_services.append((project, services))
            
    # 3. Generate and write the profile
    profile_content = generate_profile(tailscale_ip, docker_services)
    
    # Ensure profiles/ folder exists
    profiles_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "profiles")
    if not os.path.exists(profiles_dir):
        os.makedirs(profiles_dir)
        
    target_path = os.path.join(profiles_dir, "homelab.md")
    try:
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(profile_content)
        print(f"SUCCESS: Auto-discovered homelab profile written to {target_path}")
        return 0
    except Exception as e:
        print(f"Error writing profile to {target_path}: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
