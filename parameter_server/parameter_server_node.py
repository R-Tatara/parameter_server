import os
import yaml

import rclpy
from rclpy.node import Node
from ament_index_python.packages import get_package_share_directory


class ParameterServer(Node):
    def __init__(self):
        super().__init__('parameter_server_node')
        self.declare_parameter_from_yaml()

    def declare_parameter_from_yaml(self):
        # Get the YAML file in the "share" directory
        package_share_dir = get_package_share_directory('parameter_server')
        yaml_path = os.path.join(package_share_dir, 'config', 'params.yaml')

        with open(yaml_path, 'r') as file:
            data = yaml.safe_load(file)

        # Extract the parameter section for this node
        params = data['parameter_server_node']['ros__parameters']

        # Flatten nested dictionaries into a single-level dictionary
        flat_params = self.flatten_dict(params)

        # Declare each parameter
        for name, value in flat_params.items():
            self.declare_parameter(name, value)
            self.get_logger().info(f'Declared parameter: {name} = {value}')

    def flatten_dict(self, data, parent_key=''):
        # Recursively flattens a nested dictionary into a single-level dictionary
        result = {}

        for key, value in data.items():
            new_key = f'{parent_key}.{key}' if parent_key else key

            if isinstance(value, dict):
                result.update(self.flatten_dict(value, new_key))
            else:
                result[new_key] = value

        return result


def main():
    rclpy.init()
    node = ParameterServer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()
