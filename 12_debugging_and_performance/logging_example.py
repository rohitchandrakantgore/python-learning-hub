"""Configure named logging and demonstrate the most common severity levels."""

import logging


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    logger = logging.getLogger("python-learning-hub")
    logger.debug("This is hidden at INFO level")
    logger.info("Application started")
    logger.warning("A retry may be needed")


if __name__ == "__main__":
    main()
