import hashlib
import datetime

blockchain = []

def add_to_blockchain(data):
    block = {
        "timestamp": str(datetime.datetime.now()),
        "data": data,
        "hash": hashlib.sha256(str(data).encode()).hexdigest()
    }
    blockchain.append(block)