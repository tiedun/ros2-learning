import rclpy
from rclpy.node import Node

class PersonNode(Node):
    def __init__(self, node_name: str, name: str, age: int) -> None:
        super().__init__(node_name)
        self.get_logger().info("PersonNode 的 __init__ 方法被调用了")
        self.name = name
        self.age = age

    def eat(self, food_name: str) -> None:
        self.get_logger().info(f"我叫 {self.name}，今年 {self.age} 岁，正在吃 {food_name}")

def main():
    rclpy.init()
    node = PersonNode("person_node", "小黄", 10)
    node.eat("吃香蕉")
    rclpy.spin(node)
    rclpy.shutdown()
    