#include <graphics.h>
#include <math.h>

class DDA
{
private:
    int x1, y1, x2, y2;

public:
    DDA(int x1, int y1, int x2, int y2)
    {
        this->x1 = x1;
        this->y1 = y1;
        this->x2 = x2;
        this->y2 = y2;
    }

    void drawLine(int color = WHITE)
    {
        setcolor(color);

        int dx = x2 - x1;
        int dy = y2 - y1;

        int steps = abs(dx) > abs(dy) ? abs(dx) : abs(dy);

        float xInc = dx / (float)steps;
        float yInc = dy / (float)steps;

        float x = x1;
        float y = y1;

        // Plot the points
        for (int i = 0; i <= steps; i++)
        {
            putpixel(round(x), round(y), color);
            x += xInc;
            y += yInc;
        }
    }
};

int main()
{
    int gd = DETECT, gm;
    initgraph(&gd, &gm, "");

    DDA line1(50, 50, 300, 200);

    line1.drawLine(WHITE);

    getch();
    closegraph();

    return 0;
}
