from face_detect import detect_faces

def main():
    print("Face swap app running on iPad...")

    # Test image path (you will replace this with a real image later)
    test_image = "test.jpg"

    result = detect_faces(test_image)
    print(result)

if __name__ == "__main__":
    main()