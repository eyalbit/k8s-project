import pika, logging, sys, argparse, os
from argparse import RawTextHelpFormatter
from time import sleep

if __name__ == '__main__':
    examples = sys.argv[0] + " -p 5672 -s rabbitmq -m 'Hello' "
    parser = argparse.ArgumentParser(formatter_class=RawTextHelpFormatter,
                                 description='Run producer.py',
                                 epilog=examples)
    parser.add_argument('-p', '--port', action='store', dest='port', help='The port to listen on.')
    parser.add_argument('-s', '--server', action='store', dest='server', help='The RabbitMQ server.')
    parser.add_argument('-m', '--message', action='store', dest='message', help='The message to send', required=False, default='Hello')
    parser.add_argument('-r', '--repeat', action='store', dest='repeat', help='Number of times to repeat the message', required=False, default='30')

    args = parser.parse_args()
    if args.port == None:
        print("Missing required argument: -p/--port") 
        sys.exit(1)
    
    if args.server == None:
        print("Missing required argument: -s/--server")  
        sys.exit(1)

    # sleep a few seconds to allow RabbitMQ server to come up
    sleep(5)

    logging.basicConfig(level=logging.INFO)
    LOG = logging.getLogger(__name__)

    # Get credentials from environment variables or use defaults
    rabbitmq_user = os.getenv('RABBITMQ_USER', 'guest')
    rabbitmq_pass = os.getenv('RABBITMQ_PASS', 'guest')

    credentials = pika.PlainCredentials(rabbitmq_user, rabbitmq_pass)
    parameters = pika.ConnectionParameters(args.server,
                                           int(args.port),
                                           '/',
                                           credentials)
    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()
    q = channel.queue_declare('pc')
    q_name = q.method.queue

    # Turn on delivery confirmations
    channel.confirm_delivery()

    # לולאה אינסופית!
    counter = 0
    while True:
        counter += 1
        message = "{} - Message #{}".format(args.message, counter)

        try:
            channel.basic_publish(
                exchange='',
                routing_key=q_name,
                body=message,
                properties=pika.BasicProperties(delivery_mode=2)
            )
            LOG.info('Message #{} has been delivered: {}'.format(counter, message))
        except Exception as e:
            LOG.warning('Message #{} NOT delivered: {}'.format(counter, e))

        sleep(2)  # המתנה של 2 שניות בין הודעות