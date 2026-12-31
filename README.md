# Networking & Linux Infrastructure Portfolio

Hands-on networking and Linux administration labs built to demonstrate enterprise routing, VLAN segmentation, firewall policies, server automation, and packet analysis.

---

## Project 1: Multi-Branch Enterprise Network Simulation (Cisco Packet Tracer)

### Overview
Designed and configured a two-site enterprise network connecting **Kochi HQ** and **Bengaluru Branch** over a point-to-point WAN link, featuring department-level VLAN isolation, dynamic OSPF routing, and access-control security policies.

### Architecture & IP Addressing Plan

| Device / VLAN | Interface / Port | IPv4 Address | Subnet Mask | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **VLAN 10 (HR)** | `Kochi-R1 Gig0/0.10` | `192.168.10.1` | `255.255.255.0` | HR Department Gateway |
| **VLAN 20 (Engineering)** | `Kochi-R1 Gig0/0.20` | `192.168.20.1` | `255.255.255.0` | Engineering Gateway |
| **VLAN 30 (Servers)** | `Kochi-R1 Gig0/0.30` | `192.168.30.1` | `255.255.255.0` | Internal Servers Gateway |
| **WAN Link** | `Kochi-R1` ↔ `BLR-R2 (Gig0/1)` | `10.0.0.1` / `10.0.0.2` | `255.255.255.252` | Point-to-Point OSPF Link |
| **Bengaluru LAN** | `BLR-R2 Gig0/0` | `192.168.40.1` | `255.255.255.0` | Bengaluru Branch Gateway |

### Key Technologies Implemented
* **802.1Q VLANs & Trunking:** Segmented `HR`, `Engineering`, and `Servers` on `Kochi-SW1` with a trunk uplink (`Gig0/1`) to `Kochi-R1`.
* **Inter-VLAN Routing:** Configured Router-on-a-Stick sub-interfaces on `Kochi-R1`.
* **Dynamic Routing (OSPF):** Enabled single-area OSPF (`Area 0`) across `Kochi-R1` and `BLR-R2` for automatic route propagation.
* **Firewall Security (Extended ACL):** Applied an inbound ACL (`BLOCK_HR_TO_SERVERS`) on `Gig0/0.10` blocking HR (`192.168.10.0/24`) from reaching internal servers (`192.168.30.0/24`) while permitting cross-branch traffic to Bengaluru.

### Verification & Screenshots
![Network Topology](project-1-Cisco_Network/topology.png)

* **Inter-VLAN & OSPF Connectivity:** Verified end-to-end ICMP reachability from `ENG-PC` (`192.168.20.10`) to `Internal-Server` (`192.168.30.10`) and `BLR-PC` (`192.168.40.10`).
* **ACL Policy Enforcement:** Confirmed `HR-PC` (`192.168.10.10`) receives `Destination host unreachable` when pinging `192.168.30.10` while retaining reachability to `192.168.40.10`.

![ACL & OSPF Verification](project-1-Cisco_Network/acl_verification.png)

################################################################################################################################################################

---

## Project 2: Linux Server Hardening & Automated Health Monitor (Ubuntu LTS)

### Overview
Provisioned a headless **Ubuntu 26.04 LTS Server** in Oracle VirtualBox using NAT port forwarding (`2222 -> 22`, `8080 -> 80`), hardened network access with UFW, deployed an Nginx web server, and automated system health logging via Bash and Cron.

### Key Tasks Implemented
* **Remote Administration (SSH):** Configured OpenSSH server and managed the Linux instance remotely via Windows PowerShell (`ssh -p 2222`).
* **Host Firewall Hardening (UFW):** Enabled Uncomplicated Firewall (`ufw`) with a default-deny incoming policy, permitting only `OpenSSH` (Port 22) and `Nginx HTTP` (Port 80).
* **Service Deployment (Nginx):** Installed and verified Nginx serving live HTTP traffic to the host browser on `http://127.0.0.1:8080`.
* **Bash & Cron Automation ([`health_check.sh`](project-2-Linux-Monitor/health_check.sh)):** Built an executable Bash monitoring script capturing CPU load (`uptime`), memory utilization (`free -m`), root disk usage (`df -h`), and service health (`systemctl is-active nginx/ssh`), scheduled every minute via `crontab`.
  
### Verification & Screenshots
![Nginx Live Verification](project-2-Linux-Monitor/nginx_live.png)

![Automated Health Monitor Log](project-2-Linux-Monitor/linux_monitor.png)

---

## Project 3: Live Packet Capture & Protocol Analysis (Wireshark)

### Overview
Captured and inspected live network traffic on a Windows workstation using **Wireshark** and **Npcap** to analyze DNS resolution, ICMP reachability, and TCP connection establishment at the packet header level.

### Protocols & Traffic Analyzed
* **DNS Resolution (`dns` filter):** Verified UDP port 53 `Standard query A` and `Standard query response` packets resolving `example.com` after flushing the local DNS resolver cache (`ipconfig /flushdns`).
* **TCP 3-Way Handshake & HTTP (`tcp.port == 80` filter):** Inspected the complete TCP connection lifecycle—client `[SYN]`, server `[SYN, ACK]`, client `[ACK]`—followed by HTTP `HEAD` header exchange.
* **ICMP Diagnostics (`icmp` filter):** Verified Layer 3 round-trip latency and TTL values across `Echo (ping) request` and `Echo (ping) reply` packets.
* **Raw Capture Artifact:** Included [`protocol_analysis.pcapng`](project-3-Wireshark-Analysis/protocol_analysis.pcapng) for full packet-level inspection.

### Verification & Screenshots
![Wireshark DNS Query & Response](project-3-Wireshark-analysis/wireshark_dns.png)

![Wireshark TCP 3-Way Handshake](project-3-Wireshark-analysis/wireshark_tcp_http.png)

---

## Project 4: Automated Network Latency & Port Availability Monitor (Python)

### Overview
Developed a lightweight, cross-platform **Python network diagnostic utility** (`net_monitor.py`) that automates Layer 3 ICMP reachability checks and Layer 4 TCP/UDP port availability audits across critical external DNS and web endpoints.

### Key Features Implemented
* **ICMP Reachability Checks (`subprocess`):** Executes cross-platform `ping` probes (`-n 1` on Windows, `-c 1` on Linux) to verify host availability (`UP` / `DOWN`) without manual command repetition.
* **TCP/UDP Port Audits (`socket`):** Tests live socket connections with a 2-second timeout across standard infrastructure ports—DNS (`Port 53`), HTTP (`Port 80`), and HTTPS (`Port 443`)—to distinguish host-level outages from service-level firewall blocks.
* **Timestamped NOC Reporting:** Generates clean, aligned console logs with execution timestamps for rapid incident triage.
* **Source Code:** Included [`net_monitor.py`](project-4-Python-Network-Monitor/net_monitor.py) for local execution on Windows or Linux.

### Verification & Output
![Python Network Monitor Output](project-4-Python-Network-Monitor/net_monitor_output.png)


