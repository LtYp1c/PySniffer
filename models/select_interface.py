from scapy.arch.windows import get_windows_if_list
from scapy.all import get_if_list, conf
from models.helper import extract_guid

def get_interfaces():
    """
    获取所有网络接口
    """
    interfaces = get_windows_if_list()  # 获取所有接口详细信息
    data = get_if_list()    # 获取网卡 GUID 列表

    guid_set = set()
    iface_list = list()
    for item in data:
        guid = extract_guid(item)
        guid_set.add("{" + guid + "}")
        
    # # 为默认接口增加提示
    # for iface in interfaces:
    #     if iface['guid'] in str(conf.iface):
    #         iface['name'] += "（默认）"

    # 输出匹配的网卡名称
    for iface in interfaces:
        if iface['guid'] in guid_set:
            iface_list.append({'name':iface['name'], 'description':iface['description']})

    return iface_list

if __name__ == '__main__':
    print(get_interfaces())