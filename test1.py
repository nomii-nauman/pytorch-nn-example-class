import torch
import torch.nn as nn

# custom class creation for the model
class MyCustomModel1(nn.Module):

    # constructor with inputs defined by the user
    def __init__(self, input):
        super().__init__()
        self.input = input

    # function to return output of the operations
    # this function is called by the objection calling of the class
    def forward(self):
        out = self.input * 2
        return out


class MyCustomModel2(nn.Module):

    # constructor with inputs defined by the user
    def __init__(self):
        super().__init__()

    # function to return output of the operations
    def forward(self, input):
        out = input + 5
        return out


if __name__ == '__main__':

    inp = torch.tensor([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

    # create the object of the model
    model1 = MyCustomModel1(inp)
    model2 = MyCustomModel2()

    #call the forward function by calling the model function
    out1 = model1()        # return the output
    out2 = model2(inp)
    print("model1:", out1)
    print("model2: ", out2)