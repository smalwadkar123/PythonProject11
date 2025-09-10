class WhatsAppV1:

    def chat(self):
        print("chat feature")

class WhatsAppV2(WhatsAppV1):
    def audiocalling(self):
        print("audio feature")
class WhatsAppV3(WhatsAppV2):
    def videocalling(self):
        print("video feature")

W1=WhatsAppV3()
W1.chat()
W1.audiocalling()
W1.videocalling()