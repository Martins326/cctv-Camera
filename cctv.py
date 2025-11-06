import cv2
import time
import os

def minimizeWindow():
    """Minimize the current active window."""
    try:
        import win32gui, win32con
        window = win32gui.GetForegroundWindow()
        win32gui.ShowWindow(window, win32con.SW_MINIMIZE)
    except ImportError:
        print("Win32 modules not found. Minimizing window may not work on this system.")

def main():
    """Start the CCTV camera to display live feed and save the recording."""
    # Ensure the output directory exists
    output_dir = "footages"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Initialize video capture
    video = cv2.VideoCapture(0)  # Open default camera
    if not video.isOpened():
        print("Error: Could not access the camera. Check your device or configuration.")
        return
    
    # Set resolution
    video.set(3, 640)  # Width
    video.set(4, 480)  # Height
    width = int(video.get(3))
    height = int(video.get(4))
    print(f"Video resolution is set to {width} x {height}")
    print("Help:\n1. Press 'ESC' key to exit.\n2. Press 'm' to minimize the window.")
    
    # Setup video writer
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    timestamp = time.strftime("%H-%M-%d-%m-%Y")
    output_path = os.path.join(output_dir, f"recording_{timestamp}.mp4")
    output = cv2.VideoWriter(output_path, fourcc, 20.0, (width, height))
    
    try:
        while True:
            check, frame = video.read()
            if not check:
                print("Error: Failed to capture video frame. Exiting.")
                break
            
            # Add the current timestamp to the frame
            t = time.strftime("%Y-%m-%d %H:%M:%S")
            
            # Flip and add overlay
            frame = cv2.flip(frame, 1)
            cv2.rectangle(frame, (5, 5, 150, 20), (255, 255, 255), cv2.FILLED)
            cv2.putText(frame, "Camera 1", (20, 20), cv2.FONT_HERSHEY_DUPLEX, 0.5, (0, 0, 0), 1)
            cv2.putText(frame, t, (400, 460), cv2.FONT_HERSHEY_DUPLEX, 0.5, (5, 5, 5), 1)
            cv2.imshow("CCTV Camera", frame)
            output.write(frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC key
                print(f"Video footage saved: {output_path}")
                break
            elif key == ord('m'):  # Minimize window
                minimizeWindow()
    finally:
        # Release resources
        video.release()
        output.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    print("*" * 80)
    print(" " * 30 + "Welcome to CCTV software")
    print("*" * 80)
    
    while True:
        try:
            ask = int(input("Do you want to open the CCTV?\n1. Yes\n2. No\n>>> "))
            if ask == 1:
                main()
            elif ask == 2:
                print("Goodbye! Stay safe.")
                break
            else:
                print("Invalid input. Please enter 1 or 2.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
