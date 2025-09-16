from dotenv import load_dotenv
from controller import Controller

load_dotenv()

controller = Controller(documents_path='documents')
contents = controller.start()