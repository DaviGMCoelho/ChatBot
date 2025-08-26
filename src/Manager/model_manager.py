import ollama
from src.utils.utilities import Utilities

class ModelManager:
    def __init__(self, utilities: Utilities):
        self.utilities = utilities

    def get_installed_models(self):
        models_installed = []
        try:
            models = ollama.list()
            if 'models' in models:
                for model in models['models']:
                    model_name = model.get('model', model.get('name', 'Unknow'))
                    models_installed.append(model_name)
                return self.utilities.generate_message(True, models_installed)
            else:
                return self.utilities.generate_message(False, 'Nenhum modelo instalado ou estrutura inesperada')
        except Exception as e:
            return self.utilities.generate_message(False, e)
