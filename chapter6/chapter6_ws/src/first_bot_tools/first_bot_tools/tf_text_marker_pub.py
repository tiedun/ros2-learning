import rclpy
from rclpy.node import Node
from rclpy.duration import Duration

from visualization_msgs.msg import Marker, MarkerArray


class TfTextMarkerPublisher(Node):
    def __init__(self):
        super().__init__('tf_text_marker_publisher')

        self.publisher = self.create_publisher(
            MarkerArray,
            '/tf_text_labels',
            10
        )

        # 这里配置你想显示文字的坐标系
        # frame_id 是 TF 坐标系名称
        # offset 是文字相对于该坐标系原点的偏移
        self.labels = [
            {
                'frame_id': 'base_footprint',
                'text': 'base_footprint',
                'offset': (0.0, 0.0, 0.0),
            },
            {
                'frame_id': 'base_link',
                'text': 'base_link',
                'offset': (0.0, 0.0, 0.0),
            },
            {
                'frame_id': 'laser_link',
                'text': 'laser_link',
                'offset': (0.0, 0.0, 0.0),
            },
            {
                'frame_id': 'camera_link',
                'text': 'camera_link',
                'offset': (0.0, 0.0, 0.0),
            },
            {
                'frame_id': 'left_wheel_link',
                'text': 'left_wheel_link',
                'offset': (0.0, 0.0, 0.0),
            },
            {
                'frame_id': 'right_wheel_link',
                'text': 'right_wheel_link',
                'offset': (0.0, 0.0, 0.0),
            },
            {
                'frame_id': 'imu_link',
                'text': 'imu_link',
                'offset': (0.0, 0.0, 0.0),
            },
        ]

        self.timer = self.create_timer(0.5, self.publish_markers)

    def publish_markers(self):
        marker_array = MarkerArray()
        now = self.get_clock().now().to_msg()

        for index, item in enumerate(self.labels):
            marker = Marker()

            marker.header.frame_id = item['frame_id']
            marker.header.stamp = now

            marker.ns = 'tf_text_labels'
            marker.id = index

            marker.type = Marker.TEXT_VIEW_FACING
            marker.action = Marker.ADD

            x, y, z = item['offset']
            marker.pose.position.x = x
            marker.pose.position.y = y
            marker.pose.position.z = z

            marker.pose.orientation.x = 0.0
            marker.pose.orientation.y = 0.0
            marker.pose.orientation.z = 0.0
            marker.pose.orientation.w = 1.0

            # TEXT_VIEW_FACING 主要看 scale.z，表示文字高度
            marker.scale.z = 0.01

            # 文字颜色：黑色
            marker.color.r = 0.0
            marker.color.g = 0.0
            marker.color.b = 0.0
            marker.color.a = 1.0

            marker.text = item['text']

            # true 表示 RViz 会持续根据 TF 更新这个 Marker 的位置
            marker.frame_locked = True

            # 过期时间。节点停止后，文字会自动消失
            marker.lifetime = Duration(seconds=2.0).to_msg()

            marker_array.markers.append(marker)

        self.publisher.publish(marker_array)


def main():
    rclpy.init()
    node = TfTextMarkerPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()