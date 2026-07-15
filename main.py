from shared.logger import logger

from app.config.settings import settings


def main():

    logger.info(f"{settings.APP_NAME} {settings.APP_VERSION}")

    logger.info("JusticeOS Started Successfully")


if __name__ == "__main__":

    main()