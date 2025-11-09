from setuptools import setup

setup(
    name='python-lds-scriptures',
    version='1.0.0dev',
    packages=['scriptures'],
    package_data={
        'scriptures': ['data/*.json'],
    },
    include_package_data=True,
    license='MIT',
    description='Python package that parses LDS scripture URIs and formats them as human-readable strings.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    install_requires=[
        'memoize2>=0.1.1',
        'future>=0.17.1'
    ],
)
