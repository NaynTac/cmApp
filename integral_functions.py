from math import sqrt


def left_rect(func, n=1000, a=.8, b=1.6):
	
	h = (b - a) / n

	p = 0
	x = a

	while x <= b - h:
		p += func(x)
		x += h

	return h * p 


def right_rect(func, n=1000, a=.8, b=1.6):

	h = (b - a) / n

	p = 0
	x = a + h

	while x <= b:
		p += func(x)
		x += h

	return h * p 


def trap_method(func, n=1000, a=.8, b=1.6):

	h = (b - a) / n
	t = (func(a) + func(b)) / 2

	p = 0
	x = a + h

	while x <= b - h:
		p += func(x)
		x += h

	return h * (t + p)


def parab_method(func, n=1000, a=.8, b=1.6):

	h = (b - a) / n
	t = func(a) + func(b)

	p_1 = 0
	x = a + h

	while x <= b - h:
		p_1 += func(x)
		x += 2 * h

	p_2 = 0
	x = a + 2*h

	while x <= b - 2*h:
		p_2 += func(x)
		x += 2 * h

	return (h / 3) * (t + 4*p_1 + 2*p_2)


def flr_var_method(func, eps, n=2, a=.8, b=1.6):

	n_value = n
	
	I_1 = 0
	I_2 = pow(2, 100)

	while abs(I_1 - I_2) >= eps:
		I_1 = left_rect(func, n_value)
		I_2 = left_rect(func, 2 * n_value)
		n_value *= 2

	return I_2


def slr_var_method(func, eps, n=2, a=.8, b=1.6):

	hv = (b - a) / n
	s1 = 0 
	s2 = func(a + hv)
	i1 = 0
	i2 = hv * s2

	while abs(i2 - i1) >= eps:
		s1 += s2
		s2 = 0
		i1 = i2
		hd = hv
		hv /= 2

		x = a

		while x <= b - hv:
			s2 += func(x)
			x += hd

		i2 = hv * (s2 + s1)

	return i2