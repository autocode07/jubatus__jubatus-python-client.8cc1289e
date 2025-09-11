import msgpackrpc
from .types import *

class InterfaceMismatch(Exception):
    pass
class TypeMismatch(InterfaceMismatch):
    pass
class UnknownMethod(InterfaceMismatch):
    pass

def error_handler(e):
    if e == 1:
        raise UnknownMethod()
    elif e == 2:
        # TODO(unno) we cannot get which arugment is illegal
        raise TypeMismatch()
    else:
        raise msgpackrpc.error.RPCError(e)

class Client(object):

    def __init__(self, client, name):
        """TODO: Implement this function"""
        self.client = client
        self.name = name

    def call(self, method, args, ret_type, args_type):
        """TODO: Implement this function"""
        try:
            # Convert arguments to msgpack format using their types
            msgpack_args = []
            for i, arg in enumerate(args):
                msgpack_args.append(args_type[i].to_msgpack(arg))
            
            # Make the RPC call
            result = self.client.call(method, [self.name] + msgpack_args)
            
            # Convert the result from msgpack format using the return type
            return ret_type.from_msgpack(result)
            
        except msgpackrpc.error.RPCError as e:
            error_handler(e.args[0])

class ClientBase(object):
    def __init__(self, host, port, name, timeout=10):
        address = msgpackrpc.Address(host, port)
        self.client = msgpackrpc.Client(address, timeout=timeout, unpack_encoding='utf-8')
        self.jubatus_client = Client(self.client, name)

    def get_client(self):
        return self.client

    def get_name(self):
        return self.jubatus_client.name

    def set_name(self, name):
        self.jubatus_client.name = name

    def save(self, id):
        return self.jubatus_client.call("save", [id], TBool(), [TString()])

    def load(self, id):
      return self.jubatus_client.call("load", [id], TBool(), [TString()])

    def do_mix(self):
        return self.jubatus_client.call("do_mix", [], TBool(), [])

    def get_config(self):
        return self.jubatus_client.call("get_config", [], TString(), [])

    def get_status(self):
        return self.jubatus_client.call(
            "get_status",
            [],
            TMap(TString(), TMap(TString(), TString())),
            [])

    def get_proxy_status(self):
        return self.jubatus_client.call(
            "get_proxy_status",
            [],
            TMap(TString(), TMap(TString(), TString())),
            [])
