import torchvision
import torchvision.transforms as transforms
import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt
train_set = torchvision.datasets.FashionMNIST(root = ".", train=True,
download=True,
transform=transforms.ToTensor())
validation_set = torchvision.datasets.FashionMNIST(root = ".", train=False,
download=True,
transform=transforms.ToTensor())
train_loader = torch.utils.data.DataLoader(train_set, batch_size=32, shuffle=True)
validation_loader = torch.utils.data.DataLoader(validation_set, batch_size=32, shuffle=False)
# Fix the seed to be able to get the same randomness across runs and
# hence reproducible outcomes
torch.manual_seed(0)

#intialising hyperparameters for Learning rate and Epochs
LR = 0.1
EPOCHS = 30

class myCNN(nn.Module):
    def __init__(self):
        super().__init__()
        #part b
        #torch.nn.Conv2d(in_channels, out_channels, kernel_size, stride=1, padding=0, dilation=1, groups=1, bias=True, padding_mode='zeros', device=None, dtype=None)
        #first convolutional layer with kernel size 5*5, stride size 1*1, 32 output channels and 1 input channel
        self.conv_1 = nn.Conv2d(in_channels = 1, out_channels=32, kernel_size=5, stride=1)
        #relu activation for convolutional layer 1
        self.relu_1 = nn.ReLU()
        
        #part c
        #torch.nn.MaxPool2d(kernel_size, stride=None, padding=0, dilation=1, return_indices=False, ceil_mode=False)
        #max pooling layer with kernel size 2*2, stride size 2*2
        self.max_pool_1 = nn.MaxPool2d(kernel_size = 2, stride = 2)

        #part d
        #second convolutional layer with kernel size 5*5, stride size 1*1, 64 output channels and 32 input channel
        self.conv_2 = nn.Conv2d(in_channels = 32, out_channels = 64, kernel_size=5, stride=1)
        #relu activation for convolutional layer 2
        self.relu_2 = nn.ReLU()

        #part e
        #max pooling layer with kernel size 2*2, stride size 2*2
        self.max_pool_2 = nn.MaxPool2d(kernel_size = 2,stride = 2)

        #part f
        #torch.nn.Linear(in_features, out_features, bias=True, device=None, dtype=None)
        #first fully connected layer with input size (in_features) being the ouput size of max_pool_2 which is 1024 and output size (output_features) is 1024
        self.fully_connected_layer_1 = nn.Linear(in_features = 1024, out_features = 1024)
        #relu activation for fully connected layer 1
        self.relu_3 = nn.ReLU()

        #part g
        #second fully connected layer with input size (in_features) being the ouput size of fully_connected_layer_1 which is 1024 and output size (output_features) is 256
        self.fully_connected_layer_2 = nn.Linear(in_features = 1024, out_features = 256)
        #relu activation for fully connected layer 2
        self.relu_4 = nn.ReLU()

        #part h
        #output layer with input size (in_features) being the ouput size of fully_connected_layer_2 which is 256 and output size (output_features) is 10
        self.output_layer = nn.Linear(in_features = 256, out_features = 10)

       
        #torch.nn.init.xavier_uniform_(tensor, gain=1.0, generator=None)
        #intialising weights using Xavier Uniform intialisation
        nn.init.xavier_uniform_(self.conv_1.weight)
        nn.init.xavier_uniform_(self.conv_2.weight)
        nn.init.xavier_uniform_(self.fully_connected_layer_1.weight)
        nn.init.xavier_uniform_(self.fully_connected_layer_2.weight)
        nn.init.xavier_uniform_(self.output_layer.weight)

    def forward(self, x):
        #apply convolutional layer (conv_1) with x and save the results to x 
        x = self.conv_1(x)
        #apply relu activation (relu_1) on x and save the results to x
        x = self.relu_1(x)
        #apply max pooling (max_pool_1) on x and save the results to x
        x = self.max_pool_1(x)

        #apply convolutional layer (conv_2) with x and save the results to x 
        x = self.conv_2(x)
        #apply relu activation (relu_2) on x and save the results to x
        x = self.relu_2(x)
        #apply max pooling (max_pool_2) on x and save the results to x
        x = self.max_pool_2(x)

        #flatten the tensor into 1 dimensional vector so it can be passed into the fully connected layers and save the flattened tensor to x
        x = torch.flatten(x, start_dim=1)

        #pass x through the first fully connected layer (fully_connected_layer_1) and save the results to x 
        x = self.fully_connected_layer_1(x)
        #apply relu activation (relu_3) on x and save the results to x 
        x = self.relu_3(x)

        #pass x through the second fully connected layer (fully_connected_layer_2) and save the results to x 
        x = self.fully_connected_layer_2(x)
        #apply relu activation (relu_4) on x and save the results to x 
        x = self.relu_4(x)

        #pass x through the output layer and save the results to x which would be the final predictions of the model.
        x = self.output_layer(x)

        #return x which is the final predictions of the model
        return x



#code below was refactored code is from genetic.py.
#intialise myCNN model
best_model = myCNN()

# Set up the loss function and the optimizer. The optimizer is configured to optimize the weights of our neural network,
# and the learning rate is set as per earlier specification.
best_model_criterion = nn.CrossEntropyLoss()
best_model_optimizer = optim.SGD(best_model.parameters(), lr=LR)

#list to store train accuracy and validation accuracy in percentage obtained at each epoch
train_accuracy_per_epoch = []
validation_accuracy_per_epoch = []

#list to store train loss and validation loss obtained per epoch
train_loss_per_epoch = []
validation_loss_per_epoch =[]



#loop over the number of epochs specified from earlier 
for epoch in range(EPOCHS):
    best_model.train()  # Set the model to training mode
    #variables to keep track of summed training loss, Total number of items, number of correct predictions during training and size of train data
    train_total_loss = 0
    train_total_batches = len(train_loader)
    train_correct = 0
    train_total = 0

    # Process each batch of data
    for batch_idx, (data, target) in enumerate(train_loader):
        best_model_optimizer.zero_grad()  # Clear previous gradients
        train_output = best_model(data)  # Compute the model's output
        loss = best_model_criterion(train_output, target)  # Calculate loss
        loss.backward()  # Compute gradients
        best_model_optimizer.step()  # Update weights
        train_total_loss += loss.item()  # Accumulate the loss

        train_prediction = train_output.argmax(dim=1)  # Find the predicted class
        train_correct += train_prediction.eq(target).sum().item()  # Count correct predictions during training
        train_total += target.size(0)  # Total number of items


    #calculate training accuracy per epoch
    train_accuracy = (train_correct / train_total)
    #calculate training accuracy per epoch in percent
    train_accuracy_in_percent = (train_correct / train_total) * 100
    #add training accuracy per epoch in percent to list train_accuracy_per_epoch
    train_accuracy_per_epoch.append(train_accuracy_in_percent)

    #add total training loss to train_loss_per_epoch
    train_loss_per_epoch.append(train_total_loss)



    #switch to evaluation mode to evaluate models peformance during the current epoch.
    best_model.eval()
    #variables to keep track of summed test loss, Total number of items, number of correct predictions during testing and size of validation data
    val_correct = 0
    val_total = 0
    val_total_loss = 0
    val_total_batches = len(validation_loader)

    # Disable gradient computation for validation, as it isn't needed and saves memory and computation.
    with torch.no_grad():
        # Process each batch from the validation set
        for data, target in validation_loader:
            val_output = best_model(data)  # Compute the model's output
            val_prediction = val_output.argmax(dim=1)  # Find the predicted class
            val_correct += val_prediction.eq(target).sum().item()  # Count correct predictions
            val_total += target.size(0)  # Total number of items

            loss = best_model_criterion(val_output, target)  # Calculate loss
            val_total_loss += loss.item()  # Accumulate the loss

    #calculate validaton accuracy per epoch
    val_accuracy = (val_correct / val_total)
    #calculate validaton accuracy per epoch in percent
    val_accuracy_in_percent = val_accuracy * 100
    #add validaton accuracy per epoch in percent to list validation_accuracy_per_epoch
    validation_accuracy_per_epoch.append(val_accuracy_in_percent)

    #add total validation loss to validation_loss_per_epoch
    validation_loss_per_epoch.append(val_total_loss)
    
    #print the current epoch number and the models current training loss, training accuracy, training accuracy in percentage, validation loss, validation accuracy and validation accuracy in percentage
    print(f'Epoch {epoch + 1}/{EPOCHS} complete. Training Loss: {train_total_loss:.4f}. Training Accuracy: {train_accuracy:.4f}. Training Accuracy (%) {train_accuracy_in_percent:.2f}%. Validation Loss: {val_total_loss:.4f}. Validation Accuracy: {val_accuracy:.4f}. Validation Accuracy (%): {val_accuracy_in_percent:.2f}%')



#plotting training accuracy and validation accuracy per each epoch
plt.figure(figsize=(10,6))
#get the number of epochs to plot against which goes from 1 - 30 hence range is from 1-31 because the last number (31) is not included
x = range(1, EPOCHS+1)
#plot Training Accuracy per epoch with x
plt.plot(x,train_accuracy_per_epoch, label= "Training Accuracy")
#plot Validation Accuracy per epoch with x 
plt.plot(x,validation_accuracy_per_epoch, label= "Validation Accuracy")
#set x axis label
plt.xlabel('Epoch')
#set y axis label 
plt.ylabel('Accuracy (%)')
#set plot title 
plt.title('Training and Validation Accuracy Per Each Epoch')
#show all labels 
plt.legend()
#add gridline to the plot
plt.grid()
#show the plot for training accuracy and validation accuracy per each epoch
plt.show()




#plotting training loss and validation loss set per epoch
plt.figure(figsize=(10,6))
#get the number of epochs to plot against which goes from 1 - 30 hence range is from 1-31 because the last number (31) is not included
x = range(1, EPOCHS+1)
#plot Training Loss per epoch with x
plt.plot(x,train_loss_per_epoch, label= "Training Loss")
#plot Validation Loss per epoch with x 
plt.plot(x,validation_loss_per_epoch, label= "Validation Loss")
#set x axis label
plt.xlabel('Epoch')
#set y axis label 
plt.ylabel('Loss')
#set plot title 
plt.title('Training and Validation Loss Per Epoch')
#show all labels 
plt.legend()
#add gridline to the plot
plt.grid()
#show the plot for training accuracy and validation accuracy per each epoch
plt.show()       

# Save the trained model's weights for future use.
torch.save(best_model.state_dict(), 'best_cnn.pth')
print("Saved the best model's weights to 'best_cnn.pth'")
