import logging,os,sys

def get_app_mode(env=None):
    values=os.environ if env is None else env
    return values.get("APP_MODE","development")
def configure_logging(stream=None):
    logger=logging.getLogger("python_challenge"); logger.setLevel(logging.INFO); logger.handlers.clear()
    handler=logging.StreamHandler(stream or sys.stderr); handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s")); logger.addHandler(handler); logger.propagate=False; return logger
def main():
    configure_logging().info("Application mode: %s",get_app_mode())
if __name__=="__main__": main()
