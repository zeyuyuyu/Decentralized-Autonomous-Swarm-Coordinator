import time
import logging
from typing import List

from .swarm_node import SwarmNode

class SwarmManager:
    def __init__(self, nodes: List[SwarmNode]):
        self.nodes = nodes
        self.logger = logging.getLogger(__name__)

    def monitor_swarm_health(self):
        while True:
            self.logger.info('Monitoring swarm health...')
            for node in self.nodes:
                if not node.is_healthy():
                    self.logger.warning(f'Node {node.id} is unhealthy, attempting to self-heal...')
                    self.heal_node(node)
            time.sleep(60)  # Check swarm health every minute

    def heal_node(self, node: SwarmNode):
        try:
            node.restart()
            self.logger.info(f'Node {node.id} has been successfully healed.')
        except Exception as e:
            self.logger.error(f'Failed to heal node {node.id}: {e}')

    def add_node(self, node: SwarmNode):
        self.nodes.append(node)
        self.logger.info(f'Added new node {node.id} to the swarm.')

    def remove_node(self, node: SwarmNode):
        self.nodes.remove(node)
        self.logger.info(f'Removed node {node.id} from the swarm.')
