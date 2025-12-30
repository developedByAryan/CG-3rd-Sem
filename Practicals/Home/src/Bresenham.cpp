#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

class BresenhamLine
{
public:
    // Case 1: |m| < 1 (gentle slope)
    static void drawLow(int x1, int y1, int x2, int y2, int color)
    {
        int dx = x2 - x1;
        int dy = y2 - y1;
        int yi = 1;

        if (dy < 0)
        {
            yi = -1;
            dy = -dy;
        }

        int p = 2 * dy - dx;
        int y = y1;

        for (int x = x1; x <= x2; x++)
        {
            putpixel(x, y, color);
            cout << "(" << x << ", " << y << ")\n";

            if (p > 0)
            {
                y += yi;
                p += 2 * (dy - dx);
            }
            else
            {
                p += 2 * dy;
            }
        }
    }

    // Case 2: |m| > 1 (steep slope)
    static void drawHigh(int x1, int y1, int x2, int y2, int color)
    {
        int dx = x2 - x1;
        int dy = y2 - y1;
        int xi = 1;

        if (dx < 0)
        {
            xi = -1;
            dx = -dx;
        }

        int p = 2 * dx - dy;
        int x = x1;

        for (int y = y1; y <= y2; y++)
        {
            putpixel(x, y, color);
            cout << "(" << x << ", " << y << ")\n";

            if (p > 0)
            {
                x += xi;
                p += 2 * (dx - dy);
            }
            else
            {
                p += 2 * dx;
            }
        }
    }

    // Wrapper to check slope and call the correct function
    static void drawLine(int x1, int y1, int x2, int y2, int color = WHITE)
    {
        float m = float(y2 - y1) / float(x2 - x1);

        // |m| < 1
        if (fabs(m) <= 1)
        {
            if (x1 > x2)
                swap(x1, x2), swap(y1, y2);
            drawLow(x1, y1, x2, y2, color);
        }
        // |m| > 1
        else
        {
            if (y1 > y2)
                swap(x1, x2), swap(y1, y2);
            drawHigh(x1, y1, x2, y2, color);
        }
    }
};

int main()
{
    int gd = DETECT, gm;
    initgraph(&gd, &gm, "");

    int x1, y1, x2, y2;
    cout << "Enter x1 y1: ";
    cin >> x1 >> y1;

    cout << "Enter x2 y2: ";
    cin >> x2 >> y2;

    BresenhamLine::drawLine(x1, y1, x2, y2, WHITE);

    getch();
    closegraph();
    return 0;
}
