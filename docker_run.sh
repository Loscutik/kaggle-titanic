echo off
echo "Building a docker image: (docker build --rm -t titanic .)"
echo "----------------------------------"
docker build --rm -t titanic .
echo "----------------------------------"
read -p "Press enter to continue"

echo "Starting the container using the docker image: (docker run -dp 8888:8888 --name=c-titanic titanic)"
echo "----------------------------------"
docker run -dp 8888:8888 --rm --name=c-titanic titanic

echo "wait for running jupyter server"
sleep 15
docker exec c-titanic jupyter server list
echo "----------------------------------"
echo "Please open click on the link above to open jupiter lab in browser"
echo "----------------------------------"

echo "After you finish testing, press enter and I will remove container and image(s) from your OS"
read -p "Press enter to continue"

echo "----------------------------------"
echo "Stop and delete the container (docker rm -f c-titanic)"
echo "----------------------------------"
docker rm -f c-titanic
echo "----------------------------------"

echo "Delete images (docker image prune and docker image rm titanic)"
read -p "Are you agree to delete those images: titanic? Y/n " a
echo "$a"
if [ $a == "Y" ] || [ $a == "y" ]; then
  docker image rm -f titanic && docker image rm continuumio/miniconda3 && docker image prune -f 
fi

echo "----------------------------------"
echo "You have got those images:"
docker images
echo "----------------------------------"
echo "-------------END------------------"
