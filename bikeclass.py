class Bike:
    def __init__(self,color,type,size,grip,handletype):
        self.color=color
        self.type=type
        self.size=size
        self.grip=grip
        self.handletype=handletype
    def uses(self):
        print("Mountain,Black,Large,Medium,Flat")
    def changesize(self,newsize):
        self.size=newsize

BMX=Bike("BMX","Grey","Slim","Medium","Moustache")
print(BMX.size)
BMX.uses()
BMX.changesize("Fat")
print(BMX.size)

#Gravel Bikes
'''Gravel bikes are versatile bicycles designed for riding on a 
variety of surfaces, including gravel roads, dirt paths, and pavement. 
They typically feature wider tires for stability and comfort, 
relaxed geometry for long-distance riding, and mounts for accessories like racks and fenders.'''
#Mountain Bikes
'''Mountain bikes are designed for off-road cycling on rough terrains such as trails,
dirt paths, and rocky surfaces. They feature sturdy frames,
wide knobby tires for traction, suspension systems for shock absorption, 
and powerful brakes for control on steep descents. Mountain bikes are built to handle challenging 
conditions and provide stability, durability, and comfort for adventurous riding.'''
#Road Bikes
'''Road bikes are lightweight bicycles designed for speed and efficiency on paved surfaces. 
They feature narrow tires, drop handlebars, and a streamlined geometry to reduce air resistance. 
Road bikes are ideal for long-distance rides, racing, and commuting, offering quick acceleration 
and responsive handling.'''
#Hybrid Bikes
'''Hybrid bikes combine features of road and mountain bikes, making them versatile for various terrains.
They typically have a comfortable upright riding position, medium-width tires for stability.'''
#Cruiser Bikes
'''Cruiser bikes are designed for casual riding and comfort, often featuring wide, cushioned seats
and upright handlebars. They typically have wide tires for a smooth ride on paved surfaces and are ideal 
for leisurely rides around town or along the beach.'''
#Electric Bikes
'''Electric bikes, or e-bikes, are bicycles equipped with an electric motor that assists with pedaling.
They offer various levels of assistance, making it easier to tackle hills and longer distances. 
E-bikes come in various styles, including road, mountain, and hybrid, and often feature rechargeable batteries.'''
#Folding Bikes
'''Folding bikes are designed for easy storage and portability, featuring a compact frame that can be
folded in half. They are ideal for commuters and travelers who need a convenient way to carry their 
bike on public transportation or store it in small spaces.'''
#BMX Bikes
'''BMX bikes are small, sturdy bicycles designed for off-road racing and stunt riding. They feature a 
compact frame, 20-inch wheels, and a single gear for simplicity and durability.'''
