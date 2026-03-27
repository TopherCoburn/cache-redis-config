import logging
import os

class Utils:
    @staticmethod
    def get_config_path(config_file):
        return os.path.join(os.path.dirname(__file__), 'config', config_file)

    @staticmethod
    def get_log_level(level):
        try:
            return getattr(logging, level.upper())
        except AttributeError:
            raise ValueError(f"Invalid log level: {level}")

    @staticmethod
    def setup_logging(log_level, log_file):
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger('cache-redis-config')