from setuptools import find_packages, setup

package_name = 'alan_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='seyda',
    maintainer_email='seyda@todo.todo',
    description='RectangleArea sunucu ve istemci dugumleri',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'sunucu = alan_py.alan_sunucu:main',
            'istemci = alan_py.alan_istemci:main',
        ],
    },
)
