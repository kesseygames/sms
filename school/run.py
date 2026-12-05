import sys

import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))        


from app import create_app

flask_app=create_app()

if __name__== '__main__':
    flask_app.run(debug=True)


