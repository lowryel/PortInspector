#!/usr/bin/env python3
"""
Port Inspector - Find and manage services using specific ports
"""

import subprocess
import sys
import os
import platform
import json
import re
from typing import Dict, List, Optional, Tuple

class PortInspector:
    def __init__(self):
        self.os_type = platform.system()
        self.services = []

    def find_service_on_port(self, port: int) -> List[Dict]:
        """Find all services using the specified port"""
        if self.os_type == "Windows":
            return self._find_windows(port)
        elif self.os_type in ["Linux", "Darwin"]:  # Darwin = macOS
            return self._find_unix(port)
        else:
            raise OSError(f"Unsupported OS: {self.os_type}")

    def _find_windows(self, port: int) -> List[Dict]:
        """Find services using port on Windows"""
        services = []
        try:
            # Get netstat output
            cmd = f'netstat -ano | findstr :{port}'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.stdout:
                lines = result.stdout.strip().split('\n')
                for line in lines:
                    if line:
                        parts = line.split()
                        if len(parts) >= 5:
                            pid = parts[-1]
                            service_info = self._get_windows_service_info(pid)
                            if service_info:
                                services.append(service_info)
        except Exception as e:
            print(f"Error: {e}")
        
        return services

    def _get_windows_service_info(self, pid: str) -> Optional[Dict]:
        """Get detailed service info for a PID on Windows"""
        try:
            # Get process details
            cmd = f'tasklist /FI "PID eq {pid}" /FO CSV /NH'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.stdout:
                # Parse CSV output
                lines = result.stdout.strip().split('\n')
                for line in lines:
                    if line and str(pid) in line:
                        parts = line.replace('"', '').split(',')
                        return {
                            'pid': int(pid),
                            'name': parts[0] if len(parts) > 0 else 'Unknown',
                            'session': parts[1] if len(parts) > 1 else 'N/A',
                            'memory': parts[2] if len(parts) > 2 else 'N/A',
                            'status': 'Running'
                        }
        except Exception:
            pass
        
        return {
            'pid': int(pid),
            'name': 'Unknown',
            'session': 'N/A',
            'memory': 'N/A',
            'status': 'Running'
        }

    def _find_unix(self, port: int) -> List[Dict]:
        """Find services using port on Linux/macOS"""
        services = []
        try:
            # Use lsof - this works on both Linux and macOS
            cmd = f'lsof -i :{port} -n -P'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.stdout:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                for line in lines:
                    if line:
                        parts = line.split()
                        if len(parts) >= 10:
                            service = {
                                'name': parts[0],
                                'pid': int(parts[1]),
                                'user': parts[2],
                                'fd': parts[3],
                                'type': parts[4],
                                'device': parts[5],
                                'size': parts[6],
                                'node': parts[7],
                                'connection': ' '.join(parts[8:])
                            }
                            services.append(service)
        except Exception as e:
            print(f"Error: {e}")
        
        return services

    def get_service_details(self, pid: int) -> Dict:
        """Get detailed information about a service by PID"""
        details = {'pid': pid}
        
        try:
            if self.os_type == "Windows":
                cmd = f'wmic process where "ProcessId={pid}" get CommandLine,ExecutablePath /format:list'
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                if result.stdout:
                    for line in result.stdout.strip().split('\n'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            details[key.strip()] = value.strip()
            else:
                # Linux/macOS
                cmd = f'ps -p {pid} -o command='
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                if result.stdout:
                    details['command'] = result.stdout.strip()
                
                # Get additional info
                cmd = f'ps -p {pid} -o user=,time=,pcpu=,pmem='
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                if result.stdout:
                    parts = result.stdout.strip().split()
                    if len(parts) >= 4:
                        details['user'] = parts[0]
                        details['time'] = parts[1]
                        details['cpu'] = parts[2]
                        details['memory'] = parts[3]
        except Exception as e:
            print(f"Error getting details: {e}")
        
        return details

    def kill_service(self, pid: int, force: bool = False) -> bool:
        """Terminate a service by PID"""
        try:
            if self.os_type == "Windows":
                cmd = f'taskkill /PID {pid} {" /F" if force else ""}'
            else:
                cmd = f'kill {"-9 " if force else ""}{pid}'
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"✅ Service with PID {pid} terminated successfully")
                return True
            else:
                print(f"❌ Failed to terminate service: {result.stderr}")
                return False
        except Exception as e:
            print(f"❌ Error terminating service: {e}")
            return False

    def format_output(self, services: List[Dict], detailed: bool = False) -> str:
        """Format service information for display"""
        if not services:
            return "❌ No services found using this port"
        
        output = []
        output.append(f"🔍 Found {len(services)} service(s) using this port:")
        output.append("-" * 60)
        
        for idx, service in enumerate(services, 1):
            output.append(f"\n📋 Service #{idx}:")
            
            if self.os_type in ["Linux", "Darwin"]:
                output.append(f"  Name: {service.get('name', 'N/A')}")
                output.append(f"  PID: {service.get('pid', 'N/A')}")
                output.append(f"  User: {service.get('user', 'N/A')}")
                output.append(f"  Connection: {service.get('connection', 'N/A')}")
                
                if detailed:
                    pid = service.get('pid')
                    if pid:
                        details = self.get_service_details(pid)
                        output.append(f"  Full Command: {details.get('command', 'N/A')}")
                        output.append(f"  CPU: {details.get('cpu', 'N/A')}%")
                        output.append(f"  Memory: {details.get('memory', 'N/A')}%")
                        output.append(f"  Time: {details.get('time', 'N/A')}")
            else:  # Windows
                output.append(f"  Name: {service.get('name', 'N/A')}")
                output.append(f"  PID: {service.get('pid', 'N/A')}")
                output.append(f"  Session: {service.get('session', 'N/A')}")
                output.append(f"  Memory: {service.get('memory', 'N/A')}")
                output.append(f"  Status: {service.get('status', 'N/A')}")
        
        return '\n'.join(output)

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='🔍 Find and manage services using a specific port',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s 8080              # Find services on port 8080
  %(prog)s 8080 --kill       # Kill the first service on port 8080
  %(prog)s 8080 --kill-all   # Kill all services on port 8080
  %(prog)s 8080 --details    # Show detailed information
  %(prog)s 8080 --json       # Output in JSON format
        """
    )
    
    parser.add_argument('port', type=int, help='Port number to inspect')
    parser.add_argument('--kill', action='store_true', 
                       help='Kill the first service found on the port')
    parser.add_argument('--kill-all', action='store_true', 
                       help='Kill all services found on the port')
    parser.add_argument('--force', '-f', action='store_true', 
                       help='Force kill (use with --kill or --kill-all)')
    parser.add_argument('--details', '-d', action='store_true', 
                       help='Show detailed information about services')
    parser.add_argument('--json', '-j', action='store_true', 
                       help='Output in JSON format')
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Interactive mode - choose which service to kill')
    
    args = parser.parse_args()
    
    inspector = PortInspector()
    
    try:
        services = inspector.find_service_on_port(args.port)
        
        if not services:
            print(f"✅ No services found using port {args.port}")
            sys.exit(0)
        
        # Output results
        if args.json:
            print(json.dumps(services, indent=2, default=str))
        else:
            print(inspector.format_output(services, args.details))
        
        # Handle kill operations
        if args.kill and services:
            if args.interactive:
                print("\n📋 Select service to kill:")
                for idx, service in enumerate(services, 1):
                    pid = service.get('pid')
                    name = service.get('name', 'Unknown')
                    print(f"  [{idx}] PID: {pid} - {name}")
                
                try:
                    choice = int(input("\nEnter choice number (0 to cancel): "))
                    if 1 <= choice <= len(services):
                        pid = services[choice-1].get('pid')
                        if pid:
                            inspector.kill_service(pid, args.force)
                except ValueError:
                    print("❌ Invalid choice")
            else:
                pid = services[0].get('pid')
                if pid:
                    inspector.kill_service(pid, args.force)
        
        elif args.kill_all and services:
            for service in services:
                pid = service.get('pid')
                if pid:
                    inspector.kill_service(pid, args.force)
        
        elif args.interactive and services:
            print("\n📋 Service options:")
            print("  1. Kill a specific service")
            print("  2. Kill all services")
            print("  3. Get detailed info for a service")
            print("  0. Exit")
            
            try:
                choice = int(input("\nEnter choice: "))
                if choice == 1:
                    for idx, service in enumerate(services, 1):
                        pid = service.get('pid')
                        name = service.get('name', 'Unknown')
                        print(f"  [{idx}] PID: {pid} - {name}")
                    
                    sub_choice = int(input("Enter service number to kill: "))
                    if 1 <= sub_choice <= len(services):
                        pid = services[sub_choice-1].get('pid')
                        if pid:
                            inspector.kill_service(pid, args.force)
                elif choice == 2:
                    for service in services:
                        pid = service.get('pid')
                        if pid:
                            inspector.kill_service(pid, args.force)
                elif choice == 3:
                    for idx, service in enumerate(services, 1):
                        pid = service.get('pid')
                        print(f"\nService #{idx}:")
                        if pid:
                            details = inspector.get_service_details(pid)
                            for key, value in details.items():
                                print(f"  {key}: {value}")
            except ValueError:
                print("❌ Invalid choice")
    
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()