import logging
import inspect

logging.basicConfig(filename=".//Logs//automation.log",
                    format='%(asctime)s: %(levelname)s: %(message)s', datefmt='%m/%d/%Y %I:%M:%S %p',level=logging.DEBUG)
# logging.basicConfig(filename=".\\test.log")
# print('file is printed')
#logger = logging.getLogger()
#logger.setLevel(logging.INFO)

logging.info("*******setup****")
#logging.error("***this is error********")
'''
logging.basicConfig(filename=".//Logs//automation.log",
                            format='%(asctime)s: %(levelname)s: %(message)s', datefmt='%m/%d/%Y %I:%M:%S %p')
        # logging.basicConfig(filename=".\\test.log")
        # print('file is printed')
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)

        logger.info("*******setup****")
        logger.error("***this is error********")
        '''
