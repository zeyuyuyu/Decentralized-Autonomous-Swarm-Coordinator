import asyncio
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Set

@dataclass
class SwarmNode:
    node_id: str
    ip_address: str
    last_heartbeat: datetime
    status: str
    capabilities: Set[str]

class SwarmManager:
    def __init__(self):
        self.nodes: Dict[str, SwarmNode] = {}
        self.heartbeat_interval = 5  # seconds

    async def register_node(self, node_id: str, ip_address: str, capabilities: Set[str]) -> None:
        self.nodes[node_id] = SwarmNode(
            node_id=node_id,
            ip_address=ip_address,
            last_heartbeat=datetime.now(),
            status='active',
            capabilities=capabilities
        )
        print(f'Node {node_id} registered with capabilities: {capabilities}')

    async def update_heartbeat(self, node_id: str) -> None:
        if node_id in self.nodes:
            self.nodes[node_id].last_heartbeat = datetime.now()
            self.nodes[node_id].status = 'active'

    async def monitor_node_health(self) -> None:
        while True:
            current_time = datetime.now()
            for node_id, node in list(self.nodes.items()):
                time_diff = (current_time - node.last_heartbeat).total_seconds()
                if time_diff > self.heartbeat_interval * 3:
                    node.status = 'offline'
                    print(f'Node {node_id} appears to be offline')

            await asyncio.sleep(self.heartbeat_interval)

    async def get_available_nodes(self, required_capabilities: Set[str]) -> Set[str]:
        available_nodes = set()
        for node_id, node in self.nodes.items():
            if node.status == 'active' and required_capabilities.issubset(node.capabilities):
                available_nodes.add(node_id)
        return available_nodes

    async def start(self) -> None:
        print('SwarmManager starting...')
        await self.monitor_node_health()

    def get_swarm_status(self) -> Dict:
        return {
            'total_nodes': len(self.nodes),
            'active_nodes': sum(1 for n in self.nodes.values() if n.status == 'active'),
            'nodes': [
                {
                    'id': n.node_id,
                    'status': n.status,
                    'capabilities': list(n.capabilities)
                } for n in self.nodes.values()
            ]
        }
