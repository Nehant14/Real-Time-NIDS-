from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout


def build_ann(input_shape, num_classes):

    model = Sequential()

    model.add(Dense(64, activation='relu', input_shape=input_shape))
    model.add(Dense(64, activation='relu'))
    model.add(Dropout(0.3))

    model.add(Dense(num_classes, activation='softmax'))

    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )

    return model
