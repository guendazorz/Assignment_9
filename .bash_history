sudo yum update -y
sudo yum install -y python3 git
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install django requests pymongo
sudo yum update -y
sudo yum install -y python3 git
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install django requests pymongo
cd ~
django-admin startproject assignment9
cd assignment9
python manage.py startapp dna_center_cisco
nano assignment9/settings.py
nano dnac_config.py
cd ~/assignment9
nano dna_center_cisco/dnac_api.py
nano dna_center_cisco/mongo_logger.py
nano dna_center_cisco/views.py
nano dna_center_cisco/urls.py
nano assignment9/urls.py
mkdir -p dna_center_cisco/templates/dna_center_cisco
nano dna_center_cisco/templates/dna_center_cisco/base.html
nano dna_center_cisco/templates/dna_center_cisco/home.html
nano dna_center_cisco/templates/dna_center_cisco/auth.html
nano dna_center_cisco/templates/dna_center_cisco/devices.html
nano dna_center_cisco/templates/dna_center_cisco/interfaces.html
cd ~/assignment9
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
cd ~/assignment9
ls
python manage.py migrate
nano assignment9/urls.py
python manage.py runserver 0.0.0.0:8000
nano dna_center_cisco/mongo_logger.py
cd ~/assignment9
source ../venv/bin/activate    # if not already active
python manage.py runserver 0.0.0.0:8000
ssh -i /path/to/your-key.pem ec2-user@35.168.36.34   # if not already connected
cd ~/assignment9
nano dna_center_cisco/mongo_logger.py
python manage.py runserver 0.0.0.0:8000
