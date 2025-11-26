from setuptools import find_packages, setup

package_name = 'py_srvcli'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    # WICHTIG: Abhängigkeiten für Python-System hinzugefügt
    install_requires=['setuptools', 'rclpy', 'example_interfaces'],
    zip_safe=True,
    maintainer='Group 2',
    maintainer_email='you@email.com',
    description='Python client server tutorial (EtherCAT Gateway Template)',
    license='Apache License 2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            # 1. ALT: Tutorial Service (Verweist auf neue Gateway-Datei)
            'service = py_srvcli.ethercat_gateway_server:main',
            # 2. ALT: Tutorial Client (Verweist auf neue Client-Datei)
            'client = py_srvcli.ethercat_gateway_client:main',
            # 3. NEU: Beschreibender Service
            'ethercat_server = py_srvcli.ethercat_gateway_server:main',
            # 4. NEU: Beschreibender Client
            'ethercat_client = py_srvcli.ethercat_gateway_client:main',
        ],
    },
)
