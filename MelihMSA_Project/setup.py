from setuptools import setup, find_packages

setup(
    name='MelihMSA',
    version='0.1.0',
    author='Melih',
    author_email='melihcavusss@email.com', 
    description='MAFFT algoritması tabanlı Çoklu Dizi Hizalaması kütüphanesi.',
    packages=find_packages(),
    install_requires=[
        'numpy',
    ],
)