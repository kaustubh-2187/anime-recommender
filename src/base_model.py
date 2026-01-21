import tensorflow as tf
from tensorflow.keras import layers
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.layers import Activation,BatchNormalization,Input,Embedding,Dot,Dense,Flatten

from wordcloud import WordCloud

from utils.common_function import read_yaml
from src.logger import get_logger
from src.custom_exception import CustomException
import sys

logger = get_logger(__name__)

class BaseModel:
    def __init__(self, config_path):
        try:
            self.config = read_yaml(config_path)
            logger.info(f"Loaded config from config.yaml {config_path}")
        except Exception as e:
            raise CustomException("Failed during reading yaml file", sys)
    
    def RecommenderNet(self, n_users, n_anime):
        try:
            model_config = self.config["model"]
            embedding_size = model_config['embedding_size']

            user = Input(name="user",shape=[1])

            user_embedding = Embedding(name="user_embedding",input_dim=n_users,output_dim=embedding_size)(user)

            anime = Input(name="anime",shape=[1])

            anime_embedding = Embedding(name="anime_embedding",input_dim=n_anime,output_dim=embedding_size)(anime)

            x = Dot(name="dot_product" , normalize=True , axes=2)([user_embedding,anime_embedding])

            x = Flatten()(x)

            x = Dense(1,kernel_initializer='he_normal')(x)
            x = BatchNormalization()(x)
            x = Activation("sigmoid")(x)

            model = Model(inputs=[user,anime], outputs=x)
            model.compile(
                loss=model_config["loss"],
                metrics=model_config["metrics"],
                optimizer=model_config["optimizer"]
            )

            logger.info("Model Created Succesfully...")

            return model
        except Exception as e:
            logger.error(f"Error during model architecture building {e}")
            raise CustomException("Failed during model architecture creation", sys)