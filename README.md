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
![Network Topology](topology.png)

* **Inter-VLAN & OSPF Connectivity:** Verified end-to-end ICMP reachability from `ENG-PC` (`192.168.20.10`) to `Internal-Server` (`192.168.30.10`) and `BLR-PC` (`192.168.40.10`).
* **ACL Policy Enforcement:** Confirmed `HR-PC` (`192.168.10.10`) receives `Destination host unreachable` when pinging `192.168.30.10` while retaining reachability to `192.168.40.10`.

![ACL Verification](acl_verification.png)
