from demo_python_pkg.person_node import PersonNode
import rclpy 
from rclpy.node import Node

class WriterNode(PersonNode):
    def __init__(self, node_name: str, name, age, book:str) -> None:
        super().__init__(node_name, name, age)
        self.get_logger().info("WriterNode 的 __init__ 方法被调用了")
        self.book = book
    
    def write(self):
        self.get_logger().info(f"我叫 {self.name}, 今年 {self.age} 岁，正在撰写 {self.book}")
    
def main():
    rclpy.init()
    node = WriterNode("writer_node", "保尔柯察金", 18, "钢铁是怎样炼成的")
    node.eat("香蕉")
    node.write()
    rclpy.spin(node)
    rclpy.shutdown()
