import cv2
import numpy as np

def process_inspection_frame(frame):
    """
    Processes an incoming conveyor belt frame to detect defects using 
    image pre-processing, thresholding, and contour isolation.
    """
    if frame is None:
        print("Error: Blank frame received.")
        return None, "FAIL (No Input)"

    # Step 1: Convert to Grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Step 2: Apply Gaussian Blur to remove background high-frequency noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Step 3: Apply Binary Thresholding to isolate the mechanical parts from the background
    _, thresh = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY)

    # Step 4: Trace the Outer Boundary Contours
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    status = "PASS"
    output_frame = frame.copy()

    # Step 5: Execute Pass/Fail Inspection Logic on discovered components
    for idx, contour in enumerate(contours):
        # Calculate surface area of the detected object
        area = cv2.contourArea(contour)
        
        # Ignore micro noise artifacts on the conveyor belt
        if area < 500:
            continue

        # Compute a bounding box around the detected part
        x, y, w, h = cv2.boundingRect(contour)
        aspect_ratio = float(w) / h

        # DEFECT LOGIC 1: Surface Defect / Missing Component via Area Check
        # If the part is smaller or larger than nominal specifications
        if area < 2000 or area > 15000:
            status = "DEFECT DETECTED: Irregular Mass / Surface Flaw"
            box_color = (0, 0, 255) # Red for Defect
        
        # DEFECT LOGIC 2: Shape / Dimensional Anomaly via Aspect Ratio Check
        elif aspect_ratio < 0.7 or aspect_ratio > 1.3:
            status = "DEFECT DETECTED: Dimensional Deviation"
            box_color = (0, 165, 255) # Orange for Warp/Crack Anomaly
        
        else:
            box_color = (0, 255, 0) # Green for Pass

        # Draw visual bounding box and tag onto the output image
        cv2.drawContours(output_frame, [contour], -1, box_color, 2)
        cv2.rectangle(output_frame, (x, y), (x + w, y + h), box_color, 2)
        cv2.putText(output_frame, f"Part {idx+1}: {status.split(':')[0]}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, box_color, 2)

    # Draw final status on the top corner of the monitor matrix
    cv2.putText(output_frame, f"INSPECTION SYSTEM: {status}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    return output_frame, status

if __name__ == "__main__":
    # Create a dummy synthetic mechanical component image for testing/validation
    test_image = np.zeros((480, 640, 3), dtype=np.uint8)

    # Draw a perfect pass specimen (a white solid circle matching area parameters)
    cv2.circle(test_image, (320, 240), 60, (255, 255, 255), -1)
    
    print("Initializing Automated Optical Inspection Node...")
    processed_img, final_status = process_inspection_frame(test_image)
    print(f"System Check Complete. Evaluation Outcome: [ {final_status} ]")