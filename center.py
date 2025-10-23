#!/usr/bin/env python3
import rospy
from std_msgs.msg import String
import tkinter as tk

# GUI สำหรับแสดงกล่องสี
class ColorBoxGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Box")
        self.root.geometry("200x200")

        self.canvas = tk.Canvas(root, width=200, height=200)
        self.canvas.pack()

        # สร้างสี่เหลี่ยมสีเริ่มต้นเป็นสีเหลือง
        self.box = self.canvas.create_rectangle(0, 0, 200, 200, fill="Blue")

    # ฟังก์ชันอัปเดตสีของกล่อง
    def update_color(self, color):
        self.canvas.itemconfig(self.box, fill=color)


# Node ROS
class CenterNode:
    def __init__(self):
        rospy.init_node("center", anonymous=True)

        # สร้าง GUI
        self.gui = ColorBoxGUI(tk.Tk())

        # สร้าง publisher เพื่อส่งข้อมูลสีออกไป
        self.pub = rospy.Publisher("/data", String, queue_size=10)

        # Subscriber รับข้อความจาก topic /box
        rospy.Subscriber("/box", String, self.callback)

        # ตั้งค่าสี default
        self.current_color = "yellow"

        self.color_map = {
            "สีเขียว": "green",
            "สีแดง": "red",
            "สีเหลือง": "yellow"
            }
    # Callback เมื่อมีข้อความเข้ามา
    def callback(self, msg):
        color = msg.data.strip().lower()

        # ถ้าเป็นภาษาไทยที่มีใน color_map
        if color in self.color_map:
            self.current_color = self.color_map[color]
        # ถ้าเป็นภาษาอังกฤษ
        elif color in ["green", "red", "yellow"]:
            self.current_color = color
        # ค่า default
        else:
            self.current_color = "yellow"

        # ส่งข้อมูลสีออกทาง topic /data
        self.pub.publish(self.current_color)

    # loop สำหรับอัปเดต GUI กับ ROS
    def update_loop(self):
        self.gui.update_color(self.current_color)
        self.gui.root.after(100, self.update_loop)

    # เริ่ม GUI
    def run(self):
        self.update_loop()
        self.gui.root.mainloop()


if __name__ == "__main__":
    node = CenterNode()
    node.run()
