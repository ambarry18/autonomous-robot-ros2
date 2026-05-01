from setuptools import setup
import os
from glob import glob

package_name = 'vbot_perception'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Amadou Barry',
    maintainer_email='barryamadou0198@gmail.com',
    description='Traitement vision et capteurs pour VBot',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            # Les nœuds seront déclarés ici au Jalon 3
            # 'lidar_processor = vbot_perception.lidar_processor:main',
            # 'camera_processor = vbot_perception.camera_processor:main',
        ],
    },
)
