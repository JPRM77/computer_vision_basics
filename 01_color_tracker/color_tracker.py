import cv2
import numpy as np

def code ():
	vid = cv2.VideoCapture(0)

	if not vid.isOpened():
		print('Não foi possível abrir a câmera')
		return

	while True:
		ret, frame = vid.read()
		if not ret:
			break

		hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

		lower_blue = np.array([100, 150, 50])
		higher_blue = np.array([140, 255, 255])

		mask = cv2.inRange(hsv, lower_blue, higher_blue)

		mask = cv2.erode(mask, None, iterations = 2)
		mask = cv2.dilate(mask, None, iterations = 2)

		origin = cv2.bitwise_and(frame, frame, mask = mask)

		cv2.imshow('vídeo original', frame,)
		cv2.imshow('máscara para a cor azul', mask)
		cv2.imshow('máscara com objetos azuis ', origin)

		if cv2.waitKey(1) == ord('q'):
			break

	vid.release()
	cv2.DestroyAllWindows()

if __name__ ==  '__main__':
	code()
