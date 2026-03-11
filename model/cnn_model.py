from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Conv1D, Flatten, Dropout


def build_cnn(input_shape, num_classes):

    model = Sequential()

    model.add(Conv1D(32, kernel_size=2, activation='relu', input_shape=input_shape))
    model.add(Conv1D(64, kernel_size=2, activation='relu'))

    model.add(Flatten())

    model.add(Dense(64, activation='relu'))
    model.add(Dropout(0.3))

    model.add(Dense(num_classes, activation='softmax'))

    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )

    return model
